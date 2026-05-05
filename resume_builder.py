from __future__ import annotations

from dataclasses import dataclass, field
from typing import Iterable


@dataclass
class PersonalInfo:
    full_name: str
    email: str = ""
    phone: str = ""
    location: str = ""
    website: str = ""
    linkedin: str = ""
    github: str = ""

    def contact_lines(self) -> list[str]:
        items = [
            self.email,
            self.phone,
            self.location,
            self.website,
            self.linkedin,
            self.github,
        ]
        return [item for item in items if item]


@dataclass
class Education:
    institution: str
    degree: str
    field_of_study: str = ""
    start_date: str = ""
    end_date: str = ""
    grade: str = ""
    achievements: list[str] = field(default_factory=list)


@dataclass
class Certificate:
    name: str
    issuer: str
    issue_date: str = ""
    expiry_date: str = ""
    credential_id: str = ""
    credential_url: str = ""


@dataclass
class WorkExperience:
    company: str
    role: str
    start_date: str = ""
    end_date: str = ""
    location: str = ""
    responsibilities: list[str] = field(default_factory=list)
    technologies: list[str] = field(default_factory=list)


@dataclass
class Project:
    name: str
    description: str
    url: str = ""
    technologies: list[str] = field(default_factory=list)
    highlights: list[str] = field(default_factory=list)


@dataclass
class Resume:
    personal_info: PersonalInfo
    summary: str = ""
    skills: list[str] = field(default_factory=list)
    education: list[Education] = field(default_factory=list)
    certificates: list[Certificate] = field(default_factory=list)
    work_experience: list[WorkExperience] = field(default_factory=list)
    projects: list[Project] = field(default_factory=list)
    awards: list[str] = field(default_factory=list)
    languages: list[str] = field(default_factory=list)
    references: list[str] = field(default_factory=list)


class ResumeBuilder:
    def __init__(self, full_name: str, **contact: str) -> None:
        if not full_name.strip():
            raise ValueError("full_name is required")
        self.resume = Resume(PersonalInfo(full_name=full_name.strip(), **contact))

    def set_summary(self, summary: str) -> ResumeBuilder:
        self.resume.summary = summary.strip()
        return self

    def add_skill(self, skill: str) -> ResumeBuilder:
        if skill.strip():
            self.resume.skills.append(skill.strip())
        return self

    def add_skills(self, skills: Iterable[str]) -> ResumeBuilder:
        for skill in skills:
            self.add_skill(skill)
        return self

    def add_education(self, education: Education) -> ResumeBuilder:
        self.resume.education.append(education)
        return self

    def add_certificate(self, certificate: Certificate) -> ResumeBuilder:
        self.resume.certificates.append(certificate)
        return self

    def add_work_experience(self, experience: WorkExperience) -> ResumeBuilder:
        self.resume.work_experience.append(experience)
        return self

    def add_project(self, project: Project) -> ResumeBuilder:
        self.resume.projects.append(project)
        return self

    def add_award(self, award: str) -> ResumeBuilder:
        if award.strip():
            self.resume.awards.append(award.strip())
        return self

    def add_language(self, language: str) -> ResumeBuilder:
        if language.strip():
            self.resume.languages.append(language.strip())
        return self

    def add_reference(self, reference: str) -> ResumeBuilder:
        if reference.strip():
            self.resume.references.append(reference.strip())
        return self

    def build(self) -> Resume:
        return self.resume

    def to_markdown(self) -> str:
        return render_markdown(self.resume)


def render_markdown(resume: Resume) -> str:
    sections = [_render_header(resume.personal_info)]
    _append_text_section(sections, "Professional Summary", resume.summary)
    _append_list_section(sections, "Skills", resume.skills)
    _append_work_experience(sections, resume.work_experience)
    _append_education(sections, resume.education)
    _append_certificates(sections, resume.certificates)
    _append_projects(sections, resume.projects)
    _append_list_section(sections, "Awards", resume.awards)
    _append_list_section(sections, "Languages", resume.languages)
    _append_list_section(sections, "References", resume.references)
    return "\n\n".join(section for section in sections if section).strip() + "\n"


def _render_header(personal_info: PersonalInfo) -> str:
    header = f"# {personal_info.full_name}"
    contact = personal_info.contact_lines()
    if contact:
        header += "\n" + " | ".join(contact)
    return header


def _append_text_section(sections: list[str], title: str, content: str) -> None:
    if content:
        sections.append(f"## {title}\n{content}")


def _append_list_section(sections: list[str], title: str, items: list[str]) -> None:
    if items:
        sections.append(f"## {title}\n" + "\n".join(f"- {item}" for item in items))


def _append_work_experience(
    sections: list[str], experiences: list[WorkExperience]
) -> None:
    if not experiences:
        return
    entries = []
    for experience in experiences:
        title = f"### {experience.role} - {experience.company}"
        details = _join_details(
            [
                experience.location,
                _date_range(experience.start_date, experience.end_date),
            ]
        )
        lines = [title]
        if details:
            lines.append(details)
        lines.extend(f"- {item}" for item in experience.responsibilities)
        if experience.technologies:
            lines.append(f"- Technologies: {', '.join(experience.technologies)}")
        entries.append("\n".join(lines))
    sections.append("## Work Experience\n" + "\n\n".join(entries))


def _append_education(sections: list[str], education_items: list[Education]) -> None:
    if not education_items:
        return
    entries = []
    for education in education_items:
        program = " in ".join(
            part for part in [education.degree, education.field_of_study] if part
        )
        lines = [f"### {education.institution}"]
        if program:
            lines.append(program)
        details = _join_details(
            [_date_range(education.start_date, education.end_date), education.grade]
        )
        if details:
            lines.append(details)
        lines.extend(f"- {item}" for item in education.achievements)
        entries.append("\n".join(lines))
    sections.append("## Education\n" + "\n\n".join(entries))


def _append_certificates(sections: list[str], certificates: list[Certificate]) -> None:
    if not certificates:
        return
    entries = []
    for certificate in certificates:
        lines = [f"### {certificate.name}", certificate.issuer]
        details = _join_details([
            certificate.issue_date,
            f"Expires {certificate.expiry_date}" if certificate.expiry_date else "",
            (
                f"Credential ID: {certificate.credential_id}"
                if certificate.credential_id
                else ""
            ),
            certificate.credential_url,
        ])
        if details:
            lines.append(details)
        entries.append("\n".join(line for line in lines if line))
    sections.append("## Certificates\n" + "\n\n".join(entries))


def _append_projects(sections: list[str], projects: list[Project]) -> None:
    if not projects:
        return
    entries = []
    for project in projects:
        lines = [f"### {project.name}", project.description]
        if project.url:
            lines.append(project.url)
        if project.technologies:
            lines.append(f"Technologies: {', '.join(project.technologies)}")
        lines.extend(f"- {item}" for item in project.highlights)
        entries.append("\n".join(line for line in lines if line))
    sections.append("## Projects\n" + "\n\n".join(entries))


def _date_range(start_date: str, end_date: str) -> str:
    if start_date and end_date:
        return f"{start_date} - {end_date}"
    return start_date or end_date


def _join_details(details: list[str]) -> str:
    return " | ".join(detail for detail in details if detail)


def build_sample_resume() -> Resume:
    return (
        ResumeBuilder(
            "Alex Morgan",
            email="alex@example.com",
            phone="555-0100",
            location="Remote",
            linkedin="linkedin.com/in/alexmorgan",
        )
        .set_summary(
            "Product-minded software engineer with experience building "
            "user-facing tools."
        )
        .add_skills(["Python", "JavaScript", "Product Design"])
        .add_work_experience(
            WorkExperience(
                company="Example Corp",
                role="Software Engineer",
                start_date="2021",
                end_date="Present",
                responsibilities=[
                    "Built internal resume workflows",
                    "Improved form completion time by 30%",
                ],
                technologies=["Python", "React"],
            )
        )
        .add_education(
            Education(
                institution="State University",
                degree="B.S.",
                field_of_study="Computer Science",
                start_date="2017",
                end_date="2021",
                grade="GPA 3.8",
            )
        )
        .add_certificate(
            Certificate(
                name="Professional Scrum Master",
                issuer="Scrum.org",
                issue_date="2022",
                credential_id="PSM-12345",
            )
        )
        .add_project(
            Project(
                name="Portfolio Website",
                description="Personal website showcasing projects and writing.",
                url="https://example.com",
                technologies=["HTML", "CSS"],
            )
        )
        .add_language("English")
        .add_reference("Available upon request")
        .build()
    )


if __name__ == "__main__":
    print(render_markdown(build_sample_resume()))
