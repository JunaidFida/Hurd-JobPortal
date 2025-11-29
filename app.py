from collections import Counter
from datetime import datetime
from itertools import count

from flask import (
    Flask,
    abort,
    flash,
    redirect,
    render_template,
    request,
    url_for,
)

app = Flask(__name__)
app.secret_key = "development-secret"

jobs = []
job_id_sequence = count(1)


@app.route("/")
def job_list():
    """Employer view showing recently posted jobs."""
    return render_template("job_list.html", jobs=list(reversed(jobs)))


@app.route("/jobs/new", methods=["GET", "POST"])
def job_form():
    """Render the job form and persist submissions."""
    if request.method == "POST":
        return _handle_job_submission()

    return render_template(
        "job_form.html",
        form_data={},
        selected_job_funcs=[],
        skills_snapshot="",
        errors=[],
    )


@app.route("/jobs/<int:job_id>")
def job_view(job_id: int):
    job = next((j for j in jobs if j["id"] == job_id), None)
    if not job:
        abort(404)
    return render_template("job_view.html", job=job)


@app.route("/jobs")
def job_board():
    """Job explorer page with filters similar to provided mock."""
    q = request.args.get("q", "").strip().lower()
    location_text = request.args.get("where", "").strip().lower()
    remote_only = request.args.get("remote") == "on"
    job_type_filters = request.args.getlist("job_type")
    city_filters = [c for c in request.args.getlist("city") if c]
    country_filters = [c for c in request.args.getlist("country") if c]
    industry_filters = request.args.getlist("industry")
    industry_query = request.args.get("industry_query", "").strip().lower()

    def matches_filters(job):
        if q and q not in job["job_title"].lower() and q not in job["description"].lower():
            return False
        if location_text and location_text not in job["location"].lower():
            return False
        if remote_only and job["workplace"] != "Remote":
            return False
        if job_type_filters and job["employment"] not in job_type_filters:
            return False
        if city_filters and job.get("city") not in city_filters:
            return False
        if country_filters and job.get("country") not in country_filters:
            return False
        if industry_filters:
            job_industries = set(job["industries"])
            if not job_industries.intersection(industry_filters):
                return False
        return True

    filtered_jobs = [job for job in jobs if matches_filters(job)]

    workplace_counts = Counter(job["workplace"] for job in jobs)
    employment_counts = Counter(job["employment"] for job in jobs)
    city_counts = Counter(job.get("city") for job in jobs if job.get("city"))
    country_counts = Counter(job.get("country") for job in jobs if job.get("country"))
    industry_counts = Counter(
        industry for job in jobs for industry in job.get("industries", []) if industry
    )
    remote_count = sum(1 for job in jobs if job["workplace"] == "Remote")

    if industry_query:
        industry_counts = Counter(
            {name: count for name, count in industry_counts.items() if industry_query in name.lower()}
        )

    def merge_options(defaults, counts_dict):
        merged = []
        seen = set()
        for option in defaults + [opt for opt in counts_dict.keys() if opt]:
            if option and option not in seen:
                merged.append(option)
                seen.add(option)
        return merged

    filter_options = {
        "job_types": merge_options(
            ["Full-time", "Part-time", "Contract", "Internship"], employment_counts
        ),
        "workplaces": merge_options(
            ["On-site", "Remote", "Hybrid"], workplace_counts
        ),
        "cities": merge_options(
            ["Abu Dhabi", "Dubai", "Muscat"], city_counts
        ),
        "countries": merge_options(
            ["Sultanate of Oman", "United Arab Emirates"], country_counts
        ),
        "industries": merge_options(
            [
                "Administration",
                "Customer Service",
                "Financial Services",
                "Health Care",
                "Healthcare",
                "Human Resources",
            ],
            industry_counts,
        ),
    }

    return render_template(
        "job_board.html",
        jobs=filtered_jobs,
        filters={
            "q": request.args.get("q", ""),
            "where": request.args.get("where", ""),
            "remote": remote_only,
            "job_type": job_type_filters,
            "city": city_filters,
            "country": country_filters,
            "industry": industry_filters,
            "industry_query": request.args.get("industry_query", ""),
        },
        stats={
            "remote": remote_count,
            "employment": employment_counts,
            "cities": city_counts,
            "countries": country_counts,
            "industries": industry_counts,
            "total": len(jobs),
            "workplaces": workplace_counts,
        },
        filter_options=filter_options,
    )


@app.post("/jobs/<int:job_id>/apply")
def apply_to_job(job_id: int):
    job = next((j for j in jobs if j["id"] == job_id), None)
    if not job:
        abort(404)

    applicant_name = request.form.get("applicant_name", "").strip()
    applicant_email = request.form.get("applicant_email", "").strip()
    applicant_phone = request.form.get("applicant_phone", "").strip()
    applicant_message = request.form.get("applicant_message", "").strip()

    errors = []
    if not applicant_name:
        errors.append("Name is required.")
    if not applicant_email:
        errors.append("Email is required.")
    if not applicant_message:
        errors.append("A short message helps the recruiter.")

    if errors:
        for error in errors:
            flash(error, "danger")
        return redirect(url_for("job_view", job_id=job_id))

    job["applications"].append(
        {
            "name": applicant_name,
            "email": applicant_email,
            "phone": applicant_phone,
            "message": applicant_message,
            "submitted_at": datetime.utcnow(),
        }
    )

    flash("Thanks! Someone from the team will reach out soon.", "success")
    return redirect(url_for("job_view", job_id=job_id))


def _handle_job_submission():
    form = request.form
    required_fields = {
        "company": "Company",
        "jobTitle": "Job title",
        "workplace": "Workplace",
        "location": "Job location",
        "employment": "Employment type",
        "seniority": "Seniority level",
    }

    errors = [
        label for field, label in required_fields.items() if not form.get(field, "").strip()
    ]

    job_functions = form.getlist("jobFunc")
    if len(job_functions) > 3:
        errors.append("Select up to 3 job functions.")

    skills_raw = form.get("skills", "")
    skills = [s.strip() for s in skills_raw.split(",") if s.strip()]

    if errors:
        flash("Please correct the highlighted issues.", "danger")
        return render_template(
            "job_form.html",
            errors=errors,
            form_data=form,
            selected_job_funcs=job_functions,
            skills_snapshot=",".join(skills),
        )

    job_id = next(job_id_sequence)
    industries = [i.strip() for i in form.get("industries", "").split(",") if i.strip()]
    location_value = form.get("location", "").strip()
    location_parts = [part.strip() for part in location_value.split(",") if part.strip()]
    city = location_parts[0] if location_parts else location_value
    country = location_parts[-1] if len(location_parts) >= 2 else location_value

    job = {
        "id": job_id,
        "company": form.get("company", "").strip(),
        "job_title": form.get("jobTitle", "").strip(),
        "workplace": form.get("workplace"),
        "location": location_value,
        "city": city,
        "country": country,
        "employment": form.get("employment"),
        "seniority": form.get("seniority"),
        "industries": industries,
        "job_functions": job_functions,
        "description": form.get("description", "").strip(),
        "skills": skills,
        "created_at": datetime.utcnow(),
        "applications": [],
    }
    jobs.append(job)

    flash("Job posted successfully!", "success")
    return redirect(url_for("job_view", job_id=job_id))


if __name__ == "__main__":
    app.run(debug=True)
