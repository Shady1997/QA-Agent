Software Requirements Specification (SRS)
Speak Up English Academy — Training Management Platform
Reference Product:
Prepared For: Speak Up English Academy
Prepared By:
Document Version: 1.0
Date: April 2026
Status: Draft for Implementation
Confidentiality: Confidential — For Authorized Stakeholders Only

Document Control

1. Introduction
1.1 Purpose
This Software Requirements Specification (SRS) document defines the functional, non-functional, technical, operational, and compliance requirements for the Speak Up English Academy Training Management Platform.
The platform is intended to serve as a centralized ecosystem for managing:
Student lifecycle
Lead generation and CRM
Placement testing
Training operations
Learning management
Finance and payments
HR operations
Live communication and chat
Reporting and analytics
Branch operations
Digital learning experiences
This document serves as the primary reference for:
Business stakeholders
Product owners
Software architects
Development teams
QA and testing teams
DevOps teams
Third-party integrators

1.2 In-Scope
The platform shall include:
CRM and student management
Sales and marketing management
Placement test workflows
Class distribution and waitlists
Training Management System (TMS)
Learning Management System (LMS)
Live chat and communication tools
Finance and accounting support
Attendance management
Certificates and graduation workflows
HR management
Activities and events management
Inventory management
Knowledge base and documentation
Public website management
Branch management
Reporting and analytics
Notifications and reminders
Mobile-responsive access
Third-party integrations

1.3 Out-of-Scope (Explicitly Excluded)
The following items are excluded from the initial implementation unless separately approved:
Full ERP implementation
Payroll automation
Government tax filing automation
AI-based grading engine
Native desktop applications
Custom video conferencing engine
Blockchain certificates
Marketplace integrations
Biometric hardware integrations
Advanced accounting ERP replacement
Social media ad campaign automation

1.4 Stakeholders

1.5 Definitions & Acronyms

2. System Overview
2.1 Vision
The vision of the platform is to create a scalable, secure, and centralized digital ecosystem that enables Speak Up English Academy to efficiently manage all educational, administrative, and operational activities from a single unified platform.
The platform shall support:
Multi-branch operations
Hybrid learning models
Student engagement
Data-driven decisions
Secure communication
Operational automation
Academic excellence

2.2 User Roles
The system shall support the following primary user roles:

2.3 High-Level Architecture (Recommended)
Recommended architecture:
Frontend: React.js / Next.js
Backend: Node.js or .NET Core
Database: PostgreSQL / MySQL
Real-Time Services: WebSocket / Socket.IO
File Storage: AWS S3 / Azure Blob Storage
Authentication: JWT + OAuth2
Infrastructure: Docker + Kubernetes
CI/CD: GitHub Actions / GitLab CI
Monitoring: Grafana + Prometheus
Logging: ELK Stack
Architecture principles:
Modular architecture
API-first design
Scalable microservices-ready structure
Cloud-ready deployment
Secure-by-design implementation

2.4 Localization
The platform shall support:
English language
Arabic language
RTL support
Multi-timezone handling
Localization-ready content architecture

3. Functional Requirements (Master Checklist)
3.1 CRM — Student & Lead Management
The system shall provide:
Lead Management
Lead creation
Lead assignment
Lead source tracking
Lead status management
Lead notes and comments
Lead communication history
Lead tagging
Duplicate lead prevention
Lead scoring
Lead conversion workflows
Student Management
Student profile creation
Student enrollment management
Parent/guardian association
Emergency contact management
Student document upload
Student academic history
Student attendance history
Student payment history
Student status tracking
Student segmentation
Communication Tracking
SMS logs
Email logs
Call logs
WhatsApp integration support
Activity timelines

3.2 Sales & Marketing
The platform shall support:
Campaign management
Lead funnels
Sales pipeline tracking
Conversion reporting
Referral tracking
Discount and promotion management
Coupon management
Follow-up reminders
Sales KPIs dashboard
Tele-sales workflows
Bulk communication campaigns
Marketing source analytics

3.3 Placement Test
The system shall support:
Online placement tests
Offline placement entry
Automatic scoring
Manual override scoring
Skill-based evaluations
CEFR alignment
Multi-section exams
Listening support
Reading support
Writing assessments
Speaking evaluation workflow
Placement recommendations
Branch-specific placement rules
Test scheduling
Retake management
Placement analytics

3.4 Distribution & Waitlists
The system shall support:
Automated class distribution
Capacity management
Waitlist management
Priority handling
Auto-enrollment from waitlists
Distribution rules engine
Branch-aware scheduling
Student preferences handling
Schedule conflict detection
Manual override controls

3.5 Training Management (TMS Core)
3.5.1 Course Catalog
The system shall provide:
Course creation
Course categories
Levels and pathways
Prerequisites management
Learning objectives
Course duration settings
Hybrid learning support
Digital materials attachment
Course publishing workflows
Course archiving

3.5.2 Group / Class Scheduling
The platform shall support:
Class scheduling
Calendar management
Trainer assignment
Room allocation
Conflict detection
Recurring schedules
Holiday handling
Student notifications
Hybrid sessions
Virtual classroom links
Schedule modifications
Rescheduling workflows
Batch operations

3.5.3 Attendance
The platform shall support:
Attendance marking
QR attendance
Manual attendance
Late tracking
Absence tracking
Excuse submission
Attendance analytics
Student attendance reports
Parent notifications
Attendance export

3.5.4 Hybrid Support
The system shall support:
Online classes
Offline classes
Hybrid sessions
Live streaming integration
Session recordings
Virtual attendance
Online participation analytics

3.6 LMS — Learning Management
The LMS module shall support:
Learning paths
Lessons and modules
Assignments
Quizzes and exams
Discussion boards
Learning progress tracking
SCORM support
Video learning
Homework submission
Grading workflows
Trainer feedback
Certificates of completion
Student dashboards
Gamification support
Badges and achievements
Learning analytics

3.7 Live Chat (NEW Module — Critical)
3.7.1 Core Chat Features
The live chat module shall support:
One-to-one chat
Group chat
Trainer-to-student communication
Student-to-student communication
File sharing
Voice notes
Image sharing
Message reactions
Read receipts
Typing indicators
Chat search
Chat moderation
Chat notifications
Message deletion policies
Real-time synchronization
Chat history retention
Mobile responsiveness

3.7.2 Monitoring & Compliance (MANDATORY)
The system shall implement:
Automated content monitoring
Phone number detection
Email detection
Social media detection
External contact blocking
Suspicious keyword monitoring
Conversation flagging
Moderator dashboards
Compliance audit logs
Escalation workflows
Message retention policies
Legal compliance controls

3.8 Finance & Payments
The system shall support:
Student invoicing
Payment collection
Partial payments
Installment plans
Refund management
Discount handling
Tax support
Cash payments
Online payments
Financial reporting
Revenue dashboards
Branch financial segregation
Receipt generation
Payment reminders
Outstanding balance tracking

3.9 Certificates
The platform shall support:
Digital certificate generation
QR code validation
Certificate templates
Approval workflows
Completion validation
Downloadable certificates
Certificate revocation
Public certificate verification

3.10 HR Management
The HR module shall support:
Employee management
Trainer profiles
Contract tracking
Leave management
Attendance tracking
Performance evaluations
Payroll export support
Recruitment tracking
Trainer schedules
Staff permissions
Employee documents

3.11 Activities Management
The platform shall support:
Event management
Student activities
Workshops
Competitions
Registrations
Attendance tracking
Certificates for activities
Event reminders
Activity reporting

3.12 Inventory (Training Materials)
The system shall support:
Inventory tracking
Training material allocation
Book inventory
Stationary tracking
Asset management
Branch inventory segregation
Low-stock alerts
Inventory reports

3.13 Knowledge Base
The platform shall support:
Internal documentation
FAQs
Student help center
Staff knowledge base
Search functionality
Categorization
Rich content editing
File attachments
Access control
Versioning

3.14 Public Website
The public website shall support:
Course listings
Branch information
Registration forms
Lead generation forms
Placement booking
Blog management
SEO optimization
Mobile responsiveness
Multi-language support
Contact forms
Testimonials
Public announcements

3.15 Branch Management
The platform shall support:
Multi-branch architecture
Branch isolation
Branch-specific settings
Branch reporting
Branch staff assignment
Branch inventory segregation
Branch schedules
Branch performance analytics

3.16 Roles & Permissions (RBAC)
The platform shall support:
Role-based access control
Fine-grained permissions
Permission inheritance
Multi-role assignment
Branch-scoped permissions
Audit logging
Access revocation
Session management

3.17 Reports & Analytics
The system shall provide:
Operational dashboards
Student analytics
Financial analytics
Attendance analytics
Sales analytics
Trainer performance analytics
Branch performance reports
Export capabilities
Scheduled reporting
KPI dashboards
Real-time metrics

3.18 Notifications
The platform shall support:
Email notifications
SMS notifications
Push notifications
WhatsApp-ready integration
Reminders
Scheduled notifications
Notification templates
Event-based triggers
Delivery tracking

3.19 Mobile Access
The platform shall support:
Responsive web design
Mobile-first optimization
Tablet support
Progressive Web App (PWA) support
Mobile notifications
Mobile attendance workflows

4. Whitelisted Integrations
4.1 Zoom
The system shall support:
Zoom meeting creation
Automatic meeting links
Attendance synchronization
Recording synchronization
OAuth authentication

4.2 OnMeet
The platform shall support:
Session scheduling
Virtual classrooms
Participant management
Session analytics

4.3 EasyKash
The platform shall support:
Online payment processing
Payment verification
Refund workflows
Transaction synchronization
Payment callbacks/webhooks

5. Live Chat — Detailed Compliance Specification
5.1 Phone-Number Detection
The system shall:
Detect local and international phone numbers
Detect obfuscated numbers
Detect spaced and symbol-separated numbers
Flag suspicious number-sharing attempts
Automatically warn users
Block repeated violations

5.2 Email Detection
The system shall:
Detect standard email formats
Detect obfuscated emails
Detect domain-sharing attempts
Automatically mask restricted content
Log violations

5.3 Other Contact-Sharing Patterns
The platform shall detect:
Telegram usernames
WhatsApp references
Instagram handles
Facebook references
Discord IDs
External meeting invitations
External URLs

5.4 Detection Engine Behavior
The detection engine shall:
Operate in real-time
Support configurable rules
Support AI-assisted moderation
Maintain audit trails
Trigger alerts
Escalate repeated violations
Support multilingual detection

5.5 Moderator Tools
Moderators shall be able to:
Review flagged messages
Mute users
Suspend chat access
Delete messages
Escalate violations
Export audit logs
Review violation history

5.6 Privacy & Legal
The platform shall:
Comply with privacy laws
Provide consent notices
Maintain retention policies
Support data deletion requests
Secure stored conversations
Encrypt sensitive data

6. Non-Functional Requirements
6.1 Performance
The system shall:
Support at least 5,000 concurrent users
Provide page response times under 3 seconds
Support real-time messaging latency under 500ms
Support horizontal scaling
Maintain optimized database performance

6.2 Security
The platform shall:
Enforce HTTPS/TLS
Support MFA
Encrypt sensitive data
Implement RBAC
Protect against OWASP Top 10 vulnerabilities
Maintain audit logs
Support secure password policies
Support session expiration
Support rate limiting
Support IP restrictions where applicable

6.3 Privacy
The system shall:
Comply with GDPR-like privacy standards
Minimize unnecessary data collection
Support data anonymization
Support consent tracking
Allow account deletion workflows

6.4 Usability
The platform shall:
Support responsive interfaces
Maintain accessibility standards
Support keyboard navigation
Support intuitive workflows
Minimize training requirements

6.5 Reliability
The system shall:
Maintain 99.9% uptime
Support automated backups
Support disaster recovery
Support rollback procedures
Provide monitoring and alerts

6.6 Localization
The platform shall:
Support English and Arabic
Support RTL layouts
Support localized notifications
Support timezone handling

6.7 Browser Support
The platform shall support:
Google Chrome
Microsoft Edge
Mozilla Firefox
Safari
Mobile browsers

7. High-Level Data Model (Reference)
Core entities include:
Users
Students
Trainers
Leads
Branches
Courses
Classes
Attendance
Payments
Certificates
Activities
Messages
Notifications
Inventory items
Reports
Audit logs
Knowledge base articles
Relationships shall support:
Multi-branch ownership
Role-based permissions
Historical auditing
Soft deletion
Version tracking

8. Deliverables Checklist
8.1 Code & Repositories
Deliverables shall include:
Source code
Git repositories
Branch strategy
CI/CD pipelines
Environment configurations

8.2 Documentation
Required documentation:
System architecture
API documentation
Database schema
Deployment guides
User manuals
Admin manuals
Support runbooks

8.3 Testing
Required testing deliverables:
Unit tests
Integration tests
UAT testing
Security testing
Performance testing
Regression testing
Test reports

8.4 Deployment
Deployment deliverables shall include:
Production deployment
Staging environment
Backup procedures
Monitoring setup
SSL setup
Domain configuration

8.5 Knowledge Transfer
The implementation team shall provide:
Admin training
Technical walkthroughs
Operational training
Documentation handover

8.6 Source & IP
The client shall receive:
Full source ownership
Access credentials
Deployment ownership
Intellectual property rights

9. Acceptance Criteria
The project shall be considered accepted when:
All agreed modules are delivered
UAT approval is completed
Critical defects are resolved
Performance targets are met
Security validation passes
Deployment is completed successfully
Documentation is delivered
Knowledge transfer is completed

10. Suggested Phases & Milestones

11. Risks & Mitigations

12. Out-of-Scope (Reaffirmed)
The following remain excluded unless separately contracted:
Native mobile apps
Full ERP replacement
Payroll automation engine
AI grading systems
Biometric devices
Custom video-conferencing engine
Blockchain verification systems
Government integrations not explicitly listed

13. Sign-off

Appendix A — Recommended Future Enhancements
Potential future enhancements include:
Native mobile applications
AI-powered recommendations
AI attendance anomaly detection
AI student engagement scoring
Smart scheduling optimization
Gamified learning ecosystem
Parent mobile applications
AI chatbot assistant
Advanced BI dashboards
Data warehouse integration
Multi-country support
Franchise management support

Appendix B — Recommended Technology Standards

Appendix C — Recommended QA Strategy
The QA strategy should include:
Functional testing
API testing
UI testing
Security testing
Performance testing
Accessibility testing
Localization testing
Regression automation
Penetration testing
Disaster recovery validation
Recommended tools:
Playwright
Cypress
Postman
JMeter
OWASP ZAP
Burp Suite
Selenium

End of Document
