\# CloudForge Backend Setup



\## Prerequisites



\- Python 3.10 or later

\- PostgreSQL

\- Git



\## Installation



1\. Navigate to the backend directory:



&#x20;  ```bash

&#x20;  cd backend

&#x20;  ```



2\. Create a virtual environment:



&#x20;  ```bash

&#x20;  python -m venv venv

&#x20;  ```



3\. Activate the virtual environment.



&#x20;  \*\*Windows PowerShell:\*\*



&#x20;  ```powershell

&#x20;  .\\venv\\Scripts\\Activate.ps1

&#x20;  ```



&#x20;  \*\*Linux/macOS:\*\*



&#x20;  ```bash

&#x20;  source venv/bin/activate

&#x20;  ```



4\. Install the required dependencies:



&#x20;  ```bash

&#x20;  pip install -r requirements.txt

&#x20;  ```



\## Configuration



Configure the required environment variables using the `.env.example` file.



Make sure PostgreSQL is running and the database credentials are correct.



\## Database Migration



Run the following command:



```bash

alembic upgrade head

```



\## Start the Backend



```bash

python -m uvicorn app.main:app --reload

```



The backend will be available at:



`http://127.0.0.1:8000`



\## API Documentation



Open the following address after starting the backend:



`http://127.0.0.1:8000/docs`



\## Run Tests



Execute the test suite:



```bash

python -m pytest -v

```

