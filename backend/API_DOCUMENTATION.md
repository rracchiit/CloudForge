\# CloudForge API Documentation



\## Overview



CloudForge provides a REST API built using FastAPI. It manages GitHub repository registration, cloning, Docker image building, and container deployments.



\- \*\*API Name:\*\* CloudForge API

\- \*\*Version:\*\* 0.3.0

\- \*\*Framework:\*\* FastAPI

\- \*\*API Prefix:\*\* `/api/v1`



Interactive API documentation is available at `/docs` when the backend is running.



\## 1. Health Check



| Method | Endpoint | Description |

|---|---|---|

| GET | `/health` | Checks API availability |



\## 2. Application APIs



Base path: `/api/v1/apps`



| Method | Endpoint | Description |

|---|---|---|

| GET | `/` | Lists registered applications |

| POST | `/` | Registers a GitHub repository |

| GET | `/{app\_id}` | Retrieves application details |



\### Register an Application



\*\*POST\*\* `/api/v1/apps`



Example request:



```json

{

&#x20; "url": "https://github.com/owner/repository",

&#x20; "branch": "main"

}

```



The API validates the GitHub repository URL and branch name. Duplicate registrations return HTTP 409.



\## 3. GitHub APIs



Base path: `/api/v1/github`



| Method | Endpoint | Description |

|---|---|---|

| GET | `/repos/{owner}/{repo}` | Retrieves repository information |

| GET | `/repos/{owner}/{repo}/branches` | Lists repository branches |

| GET | `/clones` | Lists cloned repositories |

| POST | `/clone` | Clones a GitHub repository |

| GET | `/clones/{clone\_id}` | Retrieves clone details |

| DELETE | `/clones/{clone\_id}` | Deletes a clone and its local files |



Clone deletion validates the repository path to prevent deletion outside the CloudForge workspace.



\## 4. Deployment APIs



Base path: `/api/v1/deployments`



| Method | Endpoint | Description |

|---|---|---|

| GET | `/` | Lists deployments |

| POST | `/build` | Builds a Docker image |

| POST | `/{deployment\_id}/start` | Starts a deployment |

| POST | `/{deployment\_id}/stop` | Stops a deployment |

| POST | `/{deployment\_id}/restart` | Restarts a deployment |

| GET | `/{deployment\_id}/status` | Retrieves deployment status |

| GET | `/{deployment\_id}/logs` | Retrieves container logs |



\### Build Request



\*\*POST\*\* `/api/v1/deployments/build`



```json

{

&#x20; "application\_id": 1

}

```



\### Start Request



\*\*POST\*\* `/api/v1/deployments/{deployment\_id}/start`



```json

{

&#x20; "host\_port": 8001,

&#x20; "container\_port": 8000

}

```



\## 5. Common HTTP Status Codes



| Status Code | Meaning |

|---|---|

| 200 | Request successful |

| 201 | Resource created |

| 202 | Request accepted |

| 400 | Invalid request |

| 404 | Resource not found |

| 409 | Resource conflict |

| 500 | Internal server error |



\## 6. Running the API



Start the backend using:



```bash

python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000

```



Open the interactive Swagger documentation:



`http://127.0.0.1:8000/docs`



Health check:



`http://127.0.0.1:8000/health`

## 7. Running Backend Tests

Run the tests from the backend directory:

```bash
pytest

