\# GitHub Actions CI/CD Implementation



\## 1. Objective



I implemented a GitHub Actions CI pipeline for the Kubernetes Operations Platform to automate application validation and Docker image builds.



The objective was to ensure that backend and frontend changes are validated automatically before moving towards Kubernetes deployment.



The workflow runs when:

\- Code is pushed to the `main` branch.

\- A pull request targets the `main` branch.



Workflow location: `.github/workflows/ci.yml`



\## 2. Implementation



I designed the pipeline using three independent jobs with a dependency between application validation and Docker image builds.



\### Job 1: Backend Tests



\*\*Implementation:\*\*

\- Checked out the repository.

\- Configured Python 3.13.

\- Installed dependencies from `backend/requirements.txt`.

\- Executed backend tests using pytest.



\*\*Important configuration decision:\*\*



I configured a CI-specific database URL:



```yaml

env:

&#x20; DATABASE\_URL: "sqlite://"

```



\*\*Why I made this decision:\*\*



During the first GitHub Actions execution, backend test collection failed with a Pydantic validation error because `database\_url` was missing.



I investigated the configuration flow and found that the application initializes Pydantic Settings during module import.



My local environment had the required value in `backend/.env`, but GitHub Actions did not have access to that file.



Since the existing tests use isolated SQLite databases, I provided a SQLite database URL specifically for the backend CI job.



This resolved the configuration issue without modifying application code or exposing PostgreSQL credentials.



\### Job 2: Frontend Validation



\*\*Implementation:\*\*

\- Checked out the repository.

\- Configured Node.js 22.

\- Installed dependencies using `npm ci`.

\- Executed ESLint.

\- Generated the production build using Vite.



\*\*Why I used npm ci:\*\*



I used `npm ci` because the project maintains a `package-lock.json` file.



This ensures CI installs dependencies from the committed lockfile instead of resolving dependencies independently.



\### Job 3: Docker Image Build



After both application validation jobs complete successfully, the Docker build job starts.



I configured the dependency using:



```yaml

needs:

&#x20; - backend-test

&#x20; - frontend-validation

```



\*\*Implementation:\*\*

\- Configured Docker Buildx.

\- Built the backend Docker image.

\- Built the frontend Docker image.



Image tags:



```text

k8s-operations-platform-backend:ci

k8s-operations-platform-frontend:ci

```



I used local image builds only. Images are not published to Docker Hub or GHCR in this phase.



\## 3. Verification



I first executed the pipeline commands locally before pushing the workflow to GitHub.



\### Backend verification



Command:



```powershell

Push-Location backend

python -m pytest -v

Pop-Location

```



Result: 5 tests passed.



\### Frontend verification



Commands:



```powershell

Push-Location frontend

npm ci

npm run lint

npm run build

Pop-Location

```



Result:

\- Dependencies installed successfully.

\- ESLint completed successfully.

\- Vite production build completed successfully.



\### Docker verification



Backend:



```powershell

docker build -t k8s-operations-platform-backend:ci ./backend

```



Frontend:



```powershell

docker build -t k8s-operations-platform-frontend:ci ./frontend

```



Both Docker images built successfully.



\### GitHub Actions verification



I pushed the workflow to my GitHub repository and inspected the actual GitHub-hosted runner execution.



| Job | Result |

|---|---|

| Backend Tests | Success |

| Frontend Validation | Success |

| Docker Image Build | Success |



Total execution time: 1 minute 39 seconds.



\## 4. Engineering Decisions



\### Parallel execution



I separated backend and frontend validation because they are independent workloads.



This allows both jobs to execute simultaneously and reduces overall pipeline execution time.



\### Job dependencies



I configured the Docker build job to depend on both validation jobs.



This prevents Docker image builds from running when application validation fails.



\### Environment configuration



I kept local environment configuration separate from CI configuration.



The local `.env` file remains excluded from Git. CI receives only the test-specific configuration it requires.



\### Least privilege



I configured repository permissions as:



```yaml

permissions:

&#x20; contents: read

```



The pipeline does not require registry publishing or deployment permissions.



\### Image publishing



I intentionally excluded image publishing from this phase.



My current objective was to establish reliable application validation and Docker image construction before introducing container registry integration.



\## 5. Troubleshooting and Resolution



\### Issue 1: Backend test collection failed



\*\*Observed error:\*\*



```text

pydantic\_core.ValidationError:

database\_url

Field required

```



\*\*Investigation:\*\*



I traced the configuration initialization through:



\- `app/core/config.py`

\- `app/database/session.py`

\- `app/main.py`



I identified that `Settings()` was initialized during application import, requiring `database\_url` before pytest could collect the tests.



\*\*Resolution:\*\*



I supplied `DATABASE\_URL=sqlite://` through the backend test job.



I reproduced the same environment locally and verified that all five tests passed before pushing the correction.



\### Issue 2: Python could not locate the app package



\*\*Observed error:\*\*



```text

ModuleNotFoundError: No module named 'app'

```



\*\*Investigation:\*\*



I initially executed pytest from the repository root.



The application package is located inside `backend/app`, so Python could not resolve the import.



\*\*Resolution:\*\*



I executed pytest from the backend directory.



I configured the GitHub Actions job with:



```yaml

defaults:

&#x20; run:

&#x20;   working-directory: backend

```



\### Issue 3: Node.js engine warnings



During local dependency installation, npm reported that some packages required Node.js 22.18.0 or newer, while my local environment was running Node.js 22.16.0.



The frontend lint and production build still completed successfully.



This remains a local toolchain alignment item.



\## 6. Current Limitations



The current CI implementation validates application code and Docker image construction.



The following capabilities have not yet been implemented:



\- Docker image publishing to GHCR.

\- Container vulnerability scanning.

\- Automated Kubernetes deployment.

\- Deployment approvals.

\- Release management.

\- Runtime integration testing.

\- Immutable GitHub Actions commit SHA pinning.

\- Immutable Docker base-image digest pinning.



These capabilities will be addressed in subsequent project phases where appropriate.



\## 7. Operational Commands



\*\*Inspect workflow:\*\*



```powershell

Get-Content .github\\workflows\\ci.yml

```



\*\*Run backend tests:\*\*



```powershell

Push-Location backend

python -m pytest -v

Pop-Location

```



\*\*Run frontend validation:\*\*



```powershell

Push-Location frontend

npm ci

npm run lint

npm run build

Pop-Location

```



\*\*Build backend image:\*\*



```powershell

docker build -t k8s-operations-platform-backend:ci ./backend

```



\*\*Build frontend image:\*\*



```powershell

docker build -t k8s-operations-platform-frontend:ci ./frontend

```



\*\*Inspect Git changes:\*\*



```powershell

git status

```



\*\*Inspect recent commits:\*\*



```powershell

git log --oneline -5

```



\## 8. Implementation Outcome



I successfully implemented and verified a three-job GitHub Actions CI pipeline.



The pipeline now automatically validates backend tests, frontend code quality, frontend production builds, and both Docker image builds.



The actual GitHub Actions execution completed successfully, with all three jobs passing.



\*\*Phase 3 — GitHub Actions CI/CD: COMPLETE\*\*
