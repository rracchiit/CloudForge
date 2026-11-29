README\_FRONTEND\_ASH
# CloudForge



CloudForge is a container-based deployment platform designed to simplify application deployment using Docker and a web-based dashboard.



\## Features



\- Register applications using GitHub repositories.

\- Manage application deployments.

\- Monitor deployment status.

\- View application logs.

\- Manage container-based workloads.

\- Backend API built with FastAPI.

\- Interactive frontend built with React.



\## Tech Stack



| Component | Technology |

|---|---|

| Frontend | React, Vite |

| Backend | Python, FastAPI |

| Database | PostgreSQL |

| Containerization | Docker |

| Cache | Redis |

| API Communication | Axios |



\## Project Structure



```text

CloudForge/

├── backend/

├── frontend/

│   ├── public/

│   └── src/

├── compose.yaml

└── .env.example

```



\## Getting Started



1\. Clone the repository.

2\. Configure environment variables using `.env.example`.

3\. Install frontend dependencies:



&#x20;  ```bash

&#x20;  cd frontend

&#x20;  npm install

&#x20;  ```



4\. Start the frontend:



&#x20;  ```bash

&#x20;  npm run dev

&#x20;  ```



5\. Start the FastAPI backend from the backend directory using Uvicorn.



\## Purpose



CloudForge aims to make application deployment and management simpler through a centralized interface and container-based infrastructure.

