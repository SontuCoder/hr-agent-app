V1 will contain only:
- Authentication
- HR Admin management
- Employee management
- Department management
- Designation management
- Employee login and password change
- Role-based access control
No AI, RAG, LangGraph, leave management or attendance implementation in V1.
Part 1. Step-by-step development plan
Follow this sequence. Complete and test each step before moving to the next.
Phase 1 — Project setup
Step 1
- [ ] Create a separate GitHub repository: agentic-rag-hr-app.
- [ ] Create frontend using React + TypeScript + Vite.
- [ ] Create backend using FastAPI.
- [ ] Configure PostgreSQL.
- [ ] Configure SQLAlchemy 2.0.
- [ ] Configure Alembic.
- [ ] Create .env and .env.example.
- [ ] Configure Docker Compose.
- [ ] Create initial README.
Deliverable: Both frontend and backend start successfully.
Phase 2 — Database foundation
Step 2
Create these tables:
- [ ] users
- [ ] roles
- [ ] user_roles
- [ ] employees
- [ ] departments
- [ ] designations
- [ ] locations
- [ ] audit_logs
Implement:
- [ ] UUID primary keys.
- [ ] Foreign key relationships.
- [ ] Unique employee codes.
- [ ] Unique login emails.
- [ ] Created and updated timestamps.
- [ ] Database indexes.
- [ ] Alembic migrations.
- [ ] Initial seed data.
Deliverable: Database schema and migrations work correctly.
Phase 3 — Authentication
Step 3
- [ ] Implement password hashing using Argon2id.
- [ ] Implement login API.
- [ ] Verify email and password.
- [ ] Generate secure authentication credentials.
- [ ] Implement current-user authentication dependency.
- [ ] Implement logout and session revocation.
- [ ] Implement password change.
- [ ] Implement mandatory first-login password change.
- [ ] Implement inactive-account login rejection.
- [ ] Add login rate limiting.
Deliverable: HR Admin and employees can authenticate securely.
Phase 4 — Role-based authorization
Step 4
- [ ] Create Employee role.
- [ ] Create HR Admin role.
- [ ] Implement role assignment.
- [ ] Create authorization dependencies.
- [ ] Protect HR APIs.
- [ ] Protect employee APIs.
- [ ] Prevent employee access to another employee's private information.
- [ ] Test unauthorized requests.
Deliverable: Correct permissions are enforced by FastAPI.
Phase 5 — Department and designation management
Step 5
- [ ] Create department API.
- [ ] List departments.
- [ ] Update department.
- [ ] Activate/deactivate department.
- [ ] Create designation API.
- [ ] List designations.
- [ ] Update designation.
- [ ] Activate/deactivate designation.
Deliverable: HR can manage organizational master data.
Phase 6 — Employee management
Step 6
- [ ] Create employee form.
- [ ] Validate employee information.
- [ ] Create employee record.
- [ ] Create linked user account.
- [ ] Generate temporary password.
- [ ] Return temporary credentials to HR only once.
- [ ] List all employees.
- [ ] View individual employee details.
- [ ] Update employee details.
- [ ] Activate/deactivate employee account.
- [ ] Assign department.
- [ ] Assign designation.
- [ ] Assign reporting manager.
- [ ] Add employee search, filters and pagination.
Deliverable: HR can manage the employee directory and login accounts.
Phase 7 — Employee portal
Step 7
- [ ] Create employee login page.
- [ ] Create protected employee layout.
- [ ] Create employee dashboard.
- [ ] Create employee profile page.
- [ ] Display employee ID.
- [ ] Display department and designation.
- [ ] Display manager information.
- [ ] Implement first-login password change page.
- [ ] Implement subsequent password changes.
- [ ] Implement logout.
Deliverable: Employees can log in and view their own information.
Phase 8 — HR portal
Step 8
- [ ] Create HR login.
- [ ] Create HR dashboard.
- [ ] Create employee directory.
- [ ] Create employee registration page.
- [ ] Create employee details page.
- [ ] Create employee editing page.
- [ ] Create department management page.
- [ ] Create designation management page.
- [ ] Display generated temporary credentials once.
- [ ] Add employee status management.
Deliverable: HR has a working employee administration portal.
Phase 9 — Testing and deployment
Step 9
- [ ] Authentication unit tests.
- [ ] Employee API tests.
- [ ] Department and designation API tests.
- [ ] RBAC tests.
- [ ] First-login password tests.
- [ ] Cross-employee access tests.
- [ ] Frontend component tests.
- [ ] Playwright end-to-end tests.
- [ ] Docker deployment verification.
- [ ] Update README and API documentation.
Deliverable: V1 is tested and ready for staging.

Part 2. Complete V1 API list
Base URL:
/api/v1


1. Authentication APIs
Method	Endpoint	Purpose	Access
POST	/auth/login	Login	Public
POST	/auth/logout	Logout	Authenticated
GET	/auth/me	Get logged-in user	Authenticated
POST	/auth/change-password	Change password	Authenticated
POST	/auth/refresh	Refresh access token	Authenticated
GET	/auth/sessions	View active sessions	Authenticated
DELETE	/auth/sessions/{id}	Revoke a session	Account owner

2. Employee Management APIs
Method	Endpoint	Purpose	Access
POST	/employees	Create employee and login account	HR Admin
GET	/employees	Get employee list	HR Admin
GET	/employees/{id}	Get employee details	HR Admin
PATCH	/employees/{id}	Update employee details	HR Admin
PATCH	/employees/{id}/status	Activate/deactivate employee	HR Admin
GET	/employees/me	Get own employee profile	Employee
GET	/employees/{id}/manager	Get reporting manager	HR Admin
GET	/employees/{id}/direct-reports	Get employees reporting to an employee	HR Admin

3. Department APIs
Method	Endpoint	Purpose	Access
POST	/departments	Create department	HR Admin
GET	/departments	List departments	Authenticated
GET	/departments/{id}	Department details	Authenticated
PATCH	/departments/{id}	Update department	HR Admin
PATCH	/departments/{id}/status	Activate/deactivate	HR Admin

4. Designation APIs
Method	Endpoint	Purpose	Access
POST	/designations	Create designation	HR Admin
GET	/designations	List designations	Authenticated
GET	/designations/{id}	Designation details	Authenticated
PATCH	/designations/{id}	Update designation	HR Admin
PATCH	/designations/{id}/status	Activate/deactivate	HR Admin

5. Location APIs
Method	Endpoint	Purpose	Access
POST	/locations	Create office location	HR Admin
GET	/locations	List locations	Authenticated
GET	/locations/{id}	Location details	Authenticated
PATCH	/locations/{id}	Update location	HR Admin
PATCH	/locations/{id}/status	Activate/deactivate	HR Admin

6. User Management APIs
These APIs manage login accounts separately from employee profiles.
Method	Endpoint	Purpose	Access
GET	/users	List user accounts	HR Admin
GET	/users/{id}	Get account details	HR Admin
PATCH	/users/{id}/status	Activate/deactivate account	HR Admin
PATCH	/users/{id}/roles	Assign/change roles	HR Admin / authorized administrator
POST	/users/{id}/reset-password	Generate new temporary password	HR Admin
GET	/users/me	Get current account details	Authenticated

7. Employee Import APIs
For future bulk employee onboarding within V1:
Method	Endpoint	Purpose	Access
POST	/employees/import	Upload CSV/XLSX	HR Admin
GET	/employees/import/{job_id}	Import status	HR Admin
GET	/employees/import/{job_id}/errors	Get import errors	HR Admin
GET	/employees/import/template	Download import template	HR Admin

8. Audit Log APIs
Method	Endpoint	Purpose	Access
GET	/admin/audit-logs	List audit logs	HR Admin / authorized administrator
GET	/admin/audit-logs/{id}	View audit details	Authorized administrator


Part 3. Employee creation API — important example
This is the most important V1 business operation.

Endpoint
POST /api/v1/employees


Request:
{
  "employee_code": "EMP001",
  "first_name": "Rahul",
  "last_name": "Sharma",
  "email": "rahul@company.com",
  "phone": "9876543210",
  "department_id": "department-uuid",
  "designation_id": "designation-uuid",
  "manager_id": null,
  "location_id": "location-uuid",
  "date_of_joining": "2026-12-01"
}


Backend execution:
1. Verify HR Admin authorization.
2. Validate employee details.
3. Check duplicate employee code.
4. Check duplicate email.
5. Generate a temporary password.
6. Hash the password using Argon2id.
7. Create employee record.
8. Create linked user account.
9. Assign Employee role.
10. Set must_change_password = true.
11. Commit both records in one transaction.
12. Return the temporary password once to HR.
Example response:
{
  "success": true,
  "message": "Employee created successfully",
  "data": {
    "employee_id": "employee-uuid",
    "employee_code": "EMP001",
    "email": "rahul@company.com",
    "temporary_password": "generated-secret",
    "must_change_password": true
  }
}


The response must use TLS, avoid logging credentials and never persist the plaintext temporary password. HR must copy it before closing the one-time result.
Part 4. Password change API
Endpoint
POST /api/v1/auth/change-password


Request:
{
  "current_password": "temporary-password",
  "new_password": "NewStrongPassword@123",
  "confirm_password": "NewStrongPassword@123"
}


Response:
{
  "success": true,
  "message": "Password changed successfully"
}


After successful first-login password change:
must_change_password = false


The employee can then access the normal employee portal.
Part 5. Recommended development order
I recommend implementing these APIs in this exact order:
Priority	API group	Why first?
1	Authentication	Everything depends on identity
2	Users and Roles	Establish permissions
3	Departments	Employee dependency
4	Designations	Employee dependency
5	Locations	Employee dependency
6	Employee creation	Main HR functionality
7	Employee listing/details	HR directory
8	Employee profile	Employee portal
9	Employee update/status	HR administration
10	Password reset	Account management
11	Bulk import	Employee onboarding
12	Audit logs	Administrative traceability

Part 6. Important project rules
Let's maintain these rules while developing:
1. Every API must have a Pydantic request and response schema.
2. Business logic belongs in the service layer, not directly in route handlers.
3. Database operations belong in repositories.
4. Authentication and authorization must be separate concerns.
5. Never trust employee IDs supplied by the frontend for own-profile operations.
6. All HR write operations must be audited.
7. Every API must have positive and negative test cases.
8. Never expose password hashes or temporary credentials in ordinary employee responses.