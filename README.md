# Backend for IoT & Embedded Systems — 8-Week Course

A hands-on backend development course targeting IoT and embedded systems use cases.
Students build progressively toward a fully deployed system callable from ESP32 / Raspberry Pi devices.

## Stack

| Layer | Technology |
|---|---|
| Language | Python 3.11+ |
| Framework | FastAPI |
| Database | PostgreSQL |
| Migrations | Alembic |
| API style | REST |
| Computer vision | OpenCV |
| Messaging | MQTT (paho-mqtt + Mosquitto) |
| Deployment | Docker + docker-compose |

## Course structure

```
weeks/
  week-01/   Python & dev environment
  week-02/   REST API design with FastAPI
  week-03/   PostgreSQL & SQLAlchemy ORM
  week-04/   Database migrations with Alembic
  week-05/   Computer vision with OpenCV
  week-06/   Authentication, security & IoT tokens
  week-07/   Async, MQTT & real-time ingestion
  week-08/   Docker deployment & capstone
```

Each week contains:

```
week-XX/
  slides/        Lecture slides (Markdown)
  lab/
    starter/     Scaffold students begin from
    solution/    Reference implementation (teachers only — see branching)
  assignment/    Spec, rubric, submission instructions
  tests/         Auto-grading test scripts
  README.md      Student-facing week overview
```

## Branching strategy

| Branch | Purpose | Who pushes |
|---|---|---|
| `main` | Student-facing content only (starter code, slides, specs) | Teachers (protected) |
| `solutions` | Solution code for all weeks | Teachers only (protected) |
| `prep/week-XX` | Week preparation in progress | Teachers |
| `student/GITHUB_USERNAME/week-XX` | Student submission | Students via PR |

> Solutions are on a separate branch. Students who clone `main` never see solution code.

## Student workflow

1. **Fork** this repository to your GitHub account
2. Clone your fork locally
3. For each week, work inside `weeks/week-XX/lab/starter/`
4. When done, open a **Pull Request** from `student/YOUR_USERNAME/week-XX` → `main` of the upstream repo
5. PR title format: `[W01] Your Name — Lab submission`

See [`docs/STUDENT_GUIDE.md`](docs/STUDENT_GUIDE.md) for full instructions.

## Teacher workflow

See [`docs/TEACHER_GUIDE.md`](docs/TEACHER_GUIDE.md) for the prep workflow, branch naming, and release checklist.

## Local setup (students)

```bash
git clone https://github.com/YOUR_USERNAME/iot-backend-course.git
cd iot-backend-course
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r shared/requirements.txt
```

## Local setup (teachers — with solutions)

```bash
git clone https://github.com/ORG/iot-backend-course.git
cd iot-backend-course
git fetch origin solutions
git checkout solutions
```

## License

Course materials © 2025. Code examples MIT licensed.
