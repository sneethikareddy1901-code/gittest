import unittest

from resume_builder import (
    Certificate,
    Education,
    Project,
    ResumeBuilder,
    WorkExperience,
)


class ResumeBuilderTest(unittest.TestCase):
    def test_builds_resume_with_requested_sections(self):
        builder = (
            ResumeBuilder(
                "Jane Doe", email="jane@example.com", phone="123", location="NYC"
            )
            .set_summary("Experienced data analyst.")
            .add_skills(["Python", "SQL"])
            .add_work_experience(
                WorkExperience(
                    company="Data Co",
                    role="Analyst",
                    start_date="2020",
                    end_date="2024",
                    responsibilities=["Created dashboards"],
                    technologies=["Tableau"],
                )
            )
            .add_education(
                Education(
                    institution="City College",
                    degree="B.S.",
                    field_of_study="Statistics",
                    grade="Honors",
                    achievements=["Dean's List"],
                )
            )
            .add_certificate(
                Certificate(
                    name="AWS Certified Cloud Practitioner",
                    issuer="Amazon Web Services",
                    issue_date="2023",
                    credential_id="ABC123",
                )
            )
            .add_project(
                Project(name="Forecasting Tool", description="Predicted demand.")
            )
            .add_award("Employee of the Month")
            .add_language("English")
            .add_reference("Available upon request")
        )

        output = builder.to_markdown()

        self.assertIn("# Jane Doe", output)
        self.assertIn("jane@example.com | 123 | NYC", output)
        self.assertIn("## Professional Summary", output)
        self.assertIn("Experienced data analyst.", output)
        self.assertIn("## Skills", output)
        self.assertIn("- Python", output)
        self.assertIn("## Work Experience", output)
        self.assertIn("Analyst - Data Co", output)
        self.assertIn("Created dashboards", output)
        self.assertIn("Technologies: Tableau", output)
        self.assertIn("## Education", output)
        self.assertIn("B.S. in Statistics", output)
        self.assertIn("Dean's List", output)
        self.assertIn("## Certificates", output)
        self.assertIn("AWS Certified Cloud Practitioner", output)
        self.assertIn("## Projects", output)
        self.assertIn("Forecasting Tool", output)
        self.assertIn("## Awards", output)
        self.assertIn("Employee of the Month", output)
        self.assertIn("## Languages", output)
        self.assertIn("English", output)
        self.assertIn("## References", output)
        self.assertIn("Available upon request", output)

    def test_requires_full_name(self):
        with self.assertRaises(ValueError):
            ResumeBuilder("   ")

    def test_ignores_blank_optional_list_items(self):
        output = (
            ResumeBuilder("Jane Doe")
            .add_skill(" ")
            .add_award("Top Performer")
            .to_markdown()
        )

        self.assertNotIn("## Skills", output)
        self.assertIn("## Awards", output)
        self.assertIn("Top Performer", output)


if __name__ == "__main__":
    unittest.main()
