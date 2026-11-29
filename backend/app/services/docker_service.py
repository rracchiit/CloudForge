
import docker
from docker.errors import (
    DockerException,
    BuildError,
    APIError,
    NotFound,
)


def get_docker_client():
    """Connect to Docker Engine."""
    try:
        client = docker.from_env()
        client.ping()
        return client

    except DockerException as error:
        raise RuntimeError(f"Could not connect to Docker: {error}")


def build_docker_image(
    repository_path: str,
    image_name: str,
    tag: str = "latest"
):
    """Build a Docker image from a cloned repository."""
    client = get_docker_client()

    try:
        image, build_logs = client.images.build(
            path=repository_path,
            tag=f"{image_name}:{tag}",
            rm=True
        )

        logs = [
            log["stream"].strip()
            for log in build_logs
            if "stream" in log
        ]

        return {
            "image_id": image.id,
            "image_name": image_name,
            "tag": tag,
            "status": "BUILT",
            "logs": logs
        }

    except BuildError as error:
        logs = [
            item.get("stream", "").strip()
            for item in error.build_log
            if item.get("stream")
        ]
        raise RuntimeError(
            f"Docker image build failed: {' '.join(logs)}"
        )

    except APIError as error:
        raise RuntimeError(f"Docker API error: {error}")


def start_docker_container(
    image_name: str,
    container_port: int,
    host_port: int,
    container_name: str
):
    """Start a container from a Docker image."""
    client = get_docker_client()

    try:
        container = client.containers.run(
            image=image_name,
            detach=True,
            name=container_name,
            ports={
                f"{container_port}/tcp": host_port
            }
        )

        container.reload()

        return {
            "container_id": container.id,
            "container_name": container.name,
            "status": container.status,
            "host_port": host_port,
            "container_port": container_port,
            "deployment_url": f"http://localhost:{host_port}"
        }

    except APIError as error:
        raise RuntimeError(f"Could not start container: {error}")


def stop_docker_container(container_id: str):
    """Stop a running container."""
    client = get_docker_client()

    try:
        container = client.containers.get(container_id)
        container.stop()

        return {
            "container_id": container.id,
            "status": "STOPPED"
        }

    except NotFound:
        raise RuntimeError("Container not found.")

    except APIError as error:
        raise RuntimeError(f"Could not stop container: {error}")


def restart_docker_container(container_id: str):
    """Restart a container."""
    client = get_docker_client()

    try:
        container = client.containers.get(container_id)
        container.restart()
        container.reload()

        return {
            "container_id": container.id,
            "status": container.status
        }

    except NotFound:
        raise RuntimeError("Container not found.")

    except APIError as error:
        raise RuntimeError(f"Could not restart container: {error}")



def get_container_status(container_id: str):
    """Get the current status and state details of a container."""
    client = get_docker_client()

    try:
        container = client.containers.get(container_id)
        container.reload()

        state = container.attrs.get("State", {})

        return {
            "container_id": container.id,
            "container_name": container.name,
            "status": container.status,
            "exit_code": state.get("ExitCode"),
            "error": state.get("Error"),
            "oom_killed": state.get("OOMKilled", False),
            "finished_at": state.get("FinishedAt"),
        }

    except NotFound:
        raise RuntimeError("Container not found.")

    except APIError as error:
        raise RuntimeError(
            f"Could not get container status: {error}"
        )


def get_container_logs(container_id: str):
    """Retrieve container logs."""
    client = get_docker_client()

    try:
        container = client.containers.get(container_id)

        logs = container.logs(
            stdout=True,
            stderr=True,
            tail=100
        ).decode("utf-8", errors="replace")

        return {
            "container_id": container.id,
            "logs": logs
        }

    except NotFound:
        raise RuntimeError("Container not found.")

    except APIError as error:
        raise RuntimeError(f"Could not retrieve logs: {error}")


def get_container_metrics(container_id: str):
    """Collect live resource metrics from a Docker container."""
    client = get_docker_client()

    try:
        container = client.containers.get(container_id)
        container.reload()

        if container.status != "running":
            raise RuntimeError(
                "Container is not running. Metrics are unavailable."
            )

        stats = container.stats(stream=False)

        cpu_stats = stats.get("cpu_stats", {})
        precpu_stats = stats.get("precpu_stats", {})

        cpu_usage = cpu_stats.get("cpu_usage", {})
        precpu_usage = precpu_stats.get("cpu_usage", {})

        cpu_delta = (
            cpu_usage.get("total_usage", 0)
            - precpu_usage.get("total_usage", 0)
        )

        system_delta = (
            cpu_stats.get("system_cpu_usage", 0)
            - precpu_stats.get("system_cpu_usage", 0)
        )

        online_cpus = cpu_stats.get(
            "online_cpus",
            len(cpu_usage.get("percpu_usage", [])) or 1
        )

        cpu_percent = 0.0

        if cpu_delta > 0 and system_delta > 0:
            cpu_percent = (
                cpu_delta / system_delta
            ) * online_cpus * 100.0

        memory_stats = stats.get("memory_stats", {})
        memory_usage = memory_stats.get("usage", 0)
        memory_limit = memory_stats.get("limit", 0)

        # Exclude cache where Docker provides the relevant field.
        memory_details = memory_stats.get("stats", {})
        cache = memory_details.get(
            "inactive_file",
            memory_details.get("cache", 0)
        )

        memory_used = max(memory_usage - cache, 0)

        memory_percent = (
            (memory_used / memory_limit) * 100
            if memory_limit else 0.0
        )

        networks = stats.get("networks", {})
        network_rx = sum(
            item.get("rx_bytes", 0)
            for item in networks.values()
        )
        network_tx = sum(
            item.get("tx_bytes", 0)
            for item in networks.values()
        )

        state = container.attrs.get("State", {})
        health = state.get("Health", {})

        return {
            "container_id": container.id,
            "container_name": container.name,
            "status": container.status,
            "cpu_percent": round(cpu_percent, 2),
            "memory_usage_bytes": memory_used,
            "memory_limit_bytes": memory_limit,
            "memory_percent": round(memory_percent, 2),
            "network_rx_bytes": network_rx,
            "network_tx_bytes": network_tx,
            "restart_count": container.attrs.get(
                "RestartCount", 0
            ),
            "started_at": state.get("StartedAt"),
            "health": health.get("Status", "not_configured"),
        }

    except NotFound:
        raise RuntimeError("Container not found.")

    except APIError as error:
        raise RuntimeError(
            f"Could not retrieve container metrics: {error}"
        )
