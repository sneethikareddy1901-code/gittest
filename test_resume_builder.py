from resume_builder import ResumeBuilder


def test_resume_builder_renders_all_main_sections():
    resume = (
        ResumeBuilder("Jane Doe")
        .set_contact(
            email="jane@example.com",
            phone="555-0100",
            location="Austin, TX",
            website="https://janedoe.dev",
            linkedin="https://linkedin.com/in/janedoe",
            github="https://github.com/janedoe",
        )
        .set_summary("Software engineer focused on reliable products.")
        .add_skills("Python", "Testing")
        .add_work_experience(
            company="Acme Corp",
            role="Software Engineer",
            start_date="2021",
            end_date="Present",
            location="Remote",
            responsibilities=[
                "Built user-facing applications",
                "Improved release quality",
            ],
        )
        .add_education(
            institution="State University",
            degree="B.S.",
            field_of_study="Computer Science",
            start_date="2017",
            end_date="2021",
            location="Austin, TX",
            details=["Graduated with honors"],
        )
        .add_certificate(
            name="AWS Certified Developer",
            issuer="Amazon Web Services",
            issue_date="2023",
            credential_id="ABC123",
            credential_url="https://example.com/cert",
        )
        .add_project(
            name="Portfolio",
            description="Personal portfolio site.",
            technologies=["Python", "HTML"],
            link="https://janedoe.dev",
            highlights=["Published resume and project history"],
        )
        .add_languages("English", "Spanish")
        .add_interests("Open source")
        .to_markdown()
    )

    expected_sections = [
        "# Jane Doe",
        "## Professional Summary",
        "## Skills",
        "## Work Experience",
        "## Education",
        "## Certificates",
        "## Projects",
        "## Languages",
        "## Interests",
    ]
    for section in expected_sections:
        assert section in resume

    assert "jane@example.com | 555-0100 | Austin, TX" in resume
    assert "### Software Engineer - Acme Corp" in resume
    assert "### B.S., Computer Science" in resume
    assert "Credential ID: ABC123" in resume
    assert "Technologies: Python, HTML" in resume


def test_resume_builder_skips_empty_sections():
    resume = ResumeBuilder("Jane Doe").to_markdown()

    assert resume == "# Jane Doe\n"
