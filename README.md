# Hurd Job Portal

A modern, full-featured job portal web application built with Flask that enables employers to post job openings and allows job seekers to browse, filter, and apply for positions. The platform provides a seamless experience for both recruiters and applicants with intuitive interfaces and powerful filtering capabilities.

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-3.1.2-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## 📋 Table of Contents

- [Features](#features)
- [Screenshots](#screenshots)
- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [API Routes](#api-routes)
- [Technologies Used](#technologies-used)
- [Contributing](#contributing)
- [License](#license)

## ✨ Features

### For Employers

- **Job Posting Form**: Create detailed job listings with:
  - Company information and job title
  - Workplace type (On-site, Remote, Hybrid)
  - Location details (City, Province, Country)
  - Employment type (Full-time, Part-time, Contract)
  - Seniority level selection
  - Industry categorization
  - Job functions (up to 3 selections)
  - Detailed job description
  - Required skills management
- **Job Dashboard**: View all posted jobs in one place
- **Application Tracking**: Monitor applications received for each posting

### For Job Seekers

- **Job Board**: Browse all available positions with:
  - Search by job title or skill
  - Location-based search
  - Advanced filtering options:
    - Remote jobs toggle
    - Job type (Full-time, Part-time, Contract, Internship)
    - Workplace type (On-site, Remote, Hybrid)
    - City filter
    - Country filter
    - Industry filter with search
  - Real-time result counts
- **Job Details**: View comprehensive job information including:
  - Complete job description
  - Required skills
  - Company details
  - Application submission form
- **Application System**: Submit applications directly through the platform

## 🚀 Installation

### Prerequisites

- Python 3.9 or higher
- pip (Python package installer)
- Git (optional, for cloning)

### Step-by-Step Setup

1. **Clone the repository**

   ```bash
   git clone https://github.com/yourusername/Hurd-JobPortal.git
   cd Hurd-JobPortal
   ```

2. **Create a virtual environment**

   On Windows:

   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

   On macOS/Linux:

   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**

   ```bash
   python app.py
   ```

5. **Access the application**
   - Open your browser and navigate to `http://localhost:5000`

## 📖 Usage

### Posting a Job

1. Navigate to the job posting form (`/jobs/new`)
2. Fill in all required fields:
   - Company name
   - Job title
   - Workplace type
   - Location
   - Employment type
   - Seniority level
   - Industries (comma-separated)
   - Job functions (select up to 3)
   - Job description
   - Skills (optional, up to 10)
3. Preview your listing before submitting
4. Click "Submit Job" to publish

### Browsing Jobs

1. Visit the job board (`/jobs`)
2. Use the search bar to find jobs by title or skill
3. Apply filters using the sidebar:
   - Toggle remote jobs
   - Select job types
   - Filter by city or country
   - Search industries
4. Click on any job listing to view details

### Applying for a Job

1. Open a job listing from the job board
2. Review the complete job description
3. Click "I'm interested" button
4. Fill in the application form:
   - Your name
   - Email address
   - Phone number (optional)
   - Cover message
5. Submit your application

### Viewing Posted Jobs (Employer Dashboard)

1. Go to the home page (`/`)
2. View all your posted jobs in a table format
3. See application counts for each job
4. Click on any job to view details and applications

## 📁 Project Structure

```
Hurd-JobPortal/
│
├── app.py                 # Main Flask application file
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation
├── .gitignore            # Git ignore rules
│
├── templates/            # Jinja2 HTML templates
│   ├── layout.html       # Base template
│   ├── job_form.html     # Job posting form
│   ├── job_list.html     # Employer dashboard
│   ├── job_board.html    # Job browsing page
│   └── job_view.html     # Job detail page
│
└── static/               # Static assets
    ├── css/
    │   └── style.css     # Custom styles
    └── js/
        └── job_form.js   # Form interactions
```

## 🔌 API Routes

| Route                  | Method    | Description                               |
| ---------------------- | --------- | ----------------------------------------- |
| `/`                    | GET       | Employer dashboard - view all posted jobs |
| `/jobs/new`            | GET, POST | Job posting form                          |
| `/jobs`                | GET       | Job board - browse and filter jobs        |
| `/jobs/<job_id>`       | GET       | View detailed job information             |
| `/jobs/<job_id>/apply` | POST      | Submit job application                    |

## 🛠️ Technologies Used

### Backend

- **Flask 3.1.2** - Web framework
- **Python 3.9+** - Programming language
- **Werkzeug** - WSGI utilities
- **Jinja2** - Template engine

### Frontend

- **Bootstrap 5.3.2** - CSS framework
- **Bootstrap Icons 1.11.3** - Icon library
- **Vanilla JavaScript** - Client-side interactions

### Development Tools

- Virtual Environment - Isolated Python environment
- Git - Version control

## 🎨 Features in Detail

### Filtering System

The job board includes a comprehensive filtering system:

- **Remote Jobs**: Toggle to show only remote positions
- **Job Type**: Filter by Full-time, Part-time, Contract, or Internship
- **Workplace**: Filter by On-site, Remote, or Hybrid
- **City**: Select specific cities
- **Country**: Filter by country
- **Industry**: Search and filter by industry type

All filters show real-time counts of matching jobs.

### Form Validation

- Client-side validation for required fields
- Server-side validation before saving
- Error messages displayed to users
- Form data preservation on validation errors

### Application Management

- Applications are stored with each job posting
- Timestamp tracking for all applications
- Contact information capture (name, email, phone, message)

## 📝 Notes

- **Data Storage**: Currently uses in-memory storage (jobs are lost on server restart). For production, consider implementing a database (SQLite, PostgreSQL, etc.)
- **Secret Key**: The `app.secret_key` should be changed to a secure random string in production
- **Debug Mode**: Currently runs in debug mode for development. Disable in production

## 🔮 Future Enhancements

- [ ] Database integration (SQLite/PostgreSQL)
- [ ] User authentication and authorization
- [ ] Email notifications for new applications
- [ ] Resume/CV upload functionality
- [ ] Advanced search with keyword matching
- [ ] Job expiration dates
- [ ] Analytics dashboard for employers
- [ ] API endpoints for mobile apps
- [ ] Multi-language support

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Contribution Guidelines

- Follow PEP 8 style guide for Python code
- Add comments for complex logic
- Update documentation as needed
- Test your changes thoroughly

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👥 Authors

- **Hurd Consultancy** - _Initial work_

## 🙏 Acknowledgments

- Bootstrap team for the excellent CSS framework
- Flask community for the powerful web framework
- All contributors who help improve this project

## 📞 Support

For support, email junaidfida.dev@gmail.com or create an issue in the repository.

---

**Made with ❤️ by Junaid**
