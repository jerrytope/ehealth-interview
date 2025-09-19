# OnaData and Django JWT API Setup Guide

This README provides instructions for setting up and running the OnaData application and testing the django_jwt_api application. Follow the steps below to configure the environment, create a test form in OnaData, test the custom form submissions view, and verify the JWT API endpoints.

## Prerequisites
- Docker: Ensure Docker and Docker Compose are installed.
- Python 3.10+: Required for the django_jwt_api setup.
- Virtual Environment: For managing Python dependencies.
- Git: To clone the repository.

---

## OnaData Setup and Testing

### 1. Build and Run the OnaData Application
**Build the Docker Containers:**
```
docker-compose build
```

**Start the Containers:**
```
docker-compose up -d
```

**Verify Containers:**
```
docker ps
```
Expected output includes: `onadata-api-1`, `onadata-celery-1`, `onadata-database-1`, `onadata-cache-1`.

### 2. Create and Test a Form

**Access the Admin Panel:**
- Open: [http://localhost:8000/admin](http://localhost:8000/admin)
- Credentials: `username=temitope`, `password=12345plm`

**Create a Project:**
- Navigate: Main > Projects > Add Project
- Example values: `Name=Test Project`, `Organization=Test Org`, `Creator=temitope`

**Create an XForm:**
- Navigate: Logger > XForms > Add XForm
- Example values:
  - Title: Test Form
  - id_string: test_form_v1
  - XML Definition (simplified):

```xml
<h:html xmlns="http://www.w3.org/2002/xforms">
  <h:head>
    <h:title>Test Form</h:title>
    <model>
      <instance>
        <data id="test_form_v1">
          <name/>
        </data>
      </instance>
      <bind nodeset="/data/name" type="string"/>
    </model>
  </h:head>
  <h:body>
    <input ref="/data/name">
      <label>Enter your name</label>
    </input>
  </h:body>
</h:html>
```

- uuid: generate (example: `123e4567-e89b-12d3-a456-426614174000`)
- project: select project

**Add Test Submissions (Optional):**
```
curl -u temitope:12345plm -X POST -d '{"name": "Test User"}' http://localhost:8000/api/v1/forms/test_form_v1/data
```

### 3. Test the Custom Form Submissions View
Open: `http://localhost:8000/main/form/test_form_v1/`

Expected output:
- Shows total submissions (0, 1, ...)
- Displays JSON in `<pre>`

---

## Django JWT API Setup and Testing

### 1. Set Up the Environment

**Virtual Environment:**
```
python -m venv myenv
source myenv/bin/activate
```

**Install Dependencies:**
```
pip install -r requirements.txt
```

**Superadmin Credentials:**
- Email: `admin@example.com`
- Password: `admin123`

### 2. Test the API Endpoints

**Get Token:**
```
curl -X POST -H "Content-Type: application/json" -d '{"username":"admin@example.com","password":"admin123"}' http://localhost:8000/api/token/
```

**Refresh Token:**
```
curl -X POST -H "Content-Type: application/json" -d '{"refresh":"your_refresh_token"}' http://localhost:8000/api/token/refresh/
```

**List Products:**
```
curl -H "Authorization: Bearer <access_token>" http://localhost:8000/api/products/
```

**Product Detail:**
```
curl -H "Authorization: Bearer <access_token>" http://localhost:8000/api/products/1/
```

**User Profile:**
```
curl -H "Authorization: Bearer <access_token>" http://localhost:8000/api/profile/
```
