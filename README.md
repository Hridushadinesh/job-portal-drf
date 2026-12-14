# Job Portal API – Role-Based Recruitment Management System

A backend REST API built using **Python, Django REST Framework and SQLite** that connects recruiters and job applicants. The system provides role-based access to job management and application functionalities.

## Features

### 1. User Authentication and Profile Management
- User registration with username, email and password.
- Token-based authentication using Django REST Framework.
- Profile creation with profile picture, phone number and user role.
- Role-based access for recruiters and applicants.

### 2. Recruiter Module
- Create and manage job postings.
- View jobs posted by the authenticated recruiter.
- Retrieve, update and delete job postings.
- Validate job application deadlines to prevent past dates.

### 3. Applicant Module
- Browse available job listings.
- View individual job details.
- Search and filter jobs based on title, location, salary, experience and job type.
- Apply for jobs with resume uploads.
- Prevent duplicate applications for the same job.
- Prevent applications after the job deadline.
- View previously applied jobs.

## Technologies Used

- **Backend:** Python, Django, Django REST Framework
- **Database:** SQLite
- **Authentication:** Token Authentication
- **ORM:** Django ORM
- **API Testing:** Postman
- **Version Control:** Git and GitHub

## Project Structure

```text
Jobportal/
│
├── Jobportal/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── userApp/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   └── urls.py
│
├── recruiterApp/
│   ├── models.py
│   ├── serializer.py
│   ├── views.py
│   └── urls.py
│
├── applicantApp/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   └── urls.py
│
├── manage.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Hridushadinesh/job-portal-drf.git
```

### 2. Navigate to the Project Folder

```bash
cd job-portal-drf
```

### 3. Create a Virtual Environment

```bash
python -m venv job_env
```

### 4. Activate the Virtual Environment

**Windows:**

```bash
job_env\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file in the same directory as `manage.py` and add:

```env
SECRET_KEY=your_django_secret_key
```

### 7. Apply Migrations

```bash
python manage.py migrate
```

### 8. Run the Development Server

```bash
python manage.py runserver
```

The API will be available at:

`http://127.0.0.1:8000/`

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/user/register/` | Register a user |
| POST | `/login/` | Obtain authentication token |
| POST | `/user/profile/` | Create user profile |
| GET, POST | `/recruiter/jobcreatelist/` | List and create recruiter jobs |
| GET, PUT, PATCH, DELETE | `/recruiter/jobmodify/<id>/` | Retrieve, update or delete a job |
| GET | `/applicant/joblistview` | View job listings |
| GET | `/applicant/jobdetailview/<id>/` | View job details |
| POST | `/applicant/apply/` | Apply for a job |
| GET | `/applicant/appliedjobs/` | View applied jobs |
| GET | `/applicant/filterjob/` | Filter job listings |

## API Testing

The API endpoints were tested using **Postman**.

Protected endpoints require token authentication. Include the token in the request header:

```text
Authorization: Token your_authentication_token
```

For job applications, send the job details and resume file using `multipart/form-data`.

## Future Improvements

- Add automated API test cases.
- Implement pagination for job listings.
- Add more advanced search and filtering options.
- Improve API documentation.

---

**Developed as a backend development project using Django REST Framework.**
