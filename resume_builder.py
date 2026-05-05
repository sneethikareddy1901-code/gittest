from dataclasses import dataclass, field
from typing import Iterable


@dataclass
class Education:
    institution: str
    degree: str
    field_of_study: str = ""
    start_date: str = ""
    end_date: str = ""
    location: str = ""
    details: list[str] = field(default_factory=list)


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


@dataclass
class Project:
    name: str
    description: str = ""
    technologies: list[str] = field(default_factory=list)
    link: str = ""
    highlights: list[str] = field(default_factory=list)


@dataclass
class Award:
    title: str
    issuer: str = ""
    date: str = ""
    description: str = ""


@dataclass
class Publication:
    title: str
    publisher: str = ""
    publication_date: str = ""
    url: str = ""
    description: str = ""


@dataclass
class VolunteerExperience:
    organization: str
    role: str
    start_date: str = ""
    end_date: str = ""
    location: str = ""
    responsibilities: list[str] = field(default_factory=list)


@dataclass
class Resume:
    full_name: str
    email: str = ""
    phone: str = ""
    location: str = ""
    website: str = ""
    linkedin: str = ""
    github: str = ""
    summary: str = ""
    skills: list[str] = field(default_factory=list)
    education: list[Education] = field(default_factory=list)
    certificates: list[Certificate] = field(default_factory=list)
    work_experience: list[WorkExperience] = field(default_factory=list)
    projects: list[Project] = field(default_factory=list)
    awards: list[Award] = field(default_factory=list)
    publications: list[Publication] = field(default_factory=list)
    volunteer_experience: list[VolunteerExperience] = field(default_factory=list)
    languages: list[str] = field(default_factory=list)
    interests: list[str] = field(default_factory=list)

    def to_markdown(self) -> str:
        """Render the resume as markdown."""
        lines = [f"# {self.full_name}"]
        contact = self._contact_items()
        if contact:
            lines.extend(["", " | ".join(contact)])
        self._add_text_section(lines, "Professional Summary", self.summary)
        self._add_list_section(lines, "Skills", self.skills)
        self._add_work_experience(lines)
        self._add_education(lines)
        self._add_certificates(lines)
        self._add_projects(lines)
        self._add_awards(lines)
        self._add_publications(lines)
        self._add_volunteer_experience(lines)
        self._add_list_section(lines, "Languages", self.languages)
        self._add_list_section(lines, "Interests", self.interests)
        return "\n".join(lines).strip() + "\n"

    def _contact_items(self) -> list[str]:
        items = [
            self.email,
            self.phone,
            self.location,
            self.website,
            self.linkedin,
            self.github,
        ]
        return [item for item in items if item]

    @staticmethod
    def _add_text_section(lines: list[str], title: str, text: str) -> None:
        if text:
            lines.extend(["", f"## {title}", text])

    @staticmethod
    def _add_list_section(lines: list[str], title: str, items: Iterable[str]) -> None:
        values = [item for item in items if item]
        if values:
            lines.extend(["", f"## {title}"])
            lines.extend(f"- {item}" for item in values)

    def _add_work_experience(self, lines: list[str]) -> None:
        if not self.work_experience:
            return
        lines.extend(["", "## Work Experience"])
        for job in self.work_experience:
            lines.append(f"### {job.role} - {job.company}")
            meta = self._format_meta(
                job.location, self._date_range(job.start_date, job.end_date)
            )
            if meta:
                lines.append(meta)
            lines.extend(f"- {item}" for item in job.responsibilities if item)

    def _add_education(self, lines: list[str]) -> None:
        if not self.education:
            return
        lines.extend(["", "## Education"])
        for item in self.education:
            degree = item.degree
            if item.field_of_study:
                degree = f"{degree}, {item.field_of_study}"
            lines.append(f"### {degree}")
            meta = self._format_meta(
                item.institution,
                item.location,
                self._date_range(item.start_date, item.end_date),
            )
            if meta:
                lines.append(meta)
            lines.extend(f"- {detail}" for detail in item.details if detail)

    def _add_certificates(self, lines: list[str]) -> None:
        if not self.certificates:
            return
        lines.extend(["", "## Certificates"])
        for item in self.certificates:
            lines.append(f"### {item.name}")
            meta = self._format_meta(
                item.issuer, self._date_range(item.issue_date, item.expiry_date)
            )
            if meta:
                lines.append(meta)
            if item.credential_id:
                lines.append(f"- Credential ID: {item.credential_id}")
            if item.credential_url:
                lines.append(f"- Credential URL: {item.credential_url}")

    def _add_projects(self, lines: list[str]) -> None:
        if not self.projects:
            return
        lines.extend(["", "## Projects"])
        for project in self.projects:
            lines.append(f"### {project.name}")
            if project.description:
                lines.append(project.description)
            if project.technologies:
                lines.append(f"Technologies: {', '.join(project.technologies)}")
            if project.link:
                lines.append(f"Link: {project.link}")
            lines.extend(f"- {item}" for item in project.highlights if item)

    def _add_awards(self, lines: list[str]) -> None:
        if not self.awards:
            return
        lines.extend(["", "## Awards"])
        for award in self.awards:
            lines.append(f"### {award.title}")
            meta = self._format_meta(award.issuer, award.date)
            if meta:
                lines.append(meta)
            if award.description:
                lines.append(award.description)

    def _add_publications(self, lines: list[str]) -> None:
        if not self.publications:
            return
        lines.extend(["", "## Publications"])
        for publication in self.publications:
            lines.append(f"### {publication.title}")
            meta = self._format_meta(
                publication.publisher, publication.publication_date
            )
            if meta:
                lines.append(meta)
            if publication.url:
                lines.append(f"Link: {publication.url}")
            if publication.description:
                lines.append(publication.description)

    def _add_volunteer_experience(self, lines: list[str]) -> None:
        if not self.volunteer_experience:
            return
        lines.extend(["", "## Volunteer Experience"])
        for item in self.volunteer_experience:
            lines.append(f"### {item.role} - {item.organization}")
            meta = self._format_meta(
                item.location, self._date_range(item.start_date, item.end_date)
            )
            if meta:
                lines.append(meta)
            lines.extend(f"- {entry}" for entry in item.responsibilities if entry)

    @staticmethod
    def _date_range(start_date: str, end_date: str) -> str:
        if start_date and end_date:
            return f"{start_date} - {end_date}"
        return start_date or end_date

    @staticmethod
    def _format_meta(*parts: str) -> str:
        return " | ".join(part for part in parts if part)


class ResumeBuilder:
    def __init__(self, full_name: str):
        self.resume = Resume(full_name=full_name)

    def set_contact(
        self,
        email: str = "",
        phone: str = "",
        location: str = "",
        website: str = "",
        linkedin: str = "",
        github: str = "",
    ):
        self.resume.email = email
        self.resume.phone = phone
        self.resume.location = location
        self.resume.website = website
        self.resume.linkedin = linkedin
        self.resume.github = github
        return self

    def set_summary(self, summary: str):
        self.resume.summary = summary
        return self

    def add_skills(self, *skills: str):
        self.resume.skills.extend(skill for skill in skills if skill)
        return self

    def add_education(
        self,
        institution: str,
        degree: str,
        field_of_study: str = "",
        start_date: str = "",
        end_date: str = "",
        location: str = "",
        details: Iterable[str] = (),
    ):
        self.resume.education.append(
            Education(
                institution,
                degree,
                field_of_study,
                start_date,
                end_date,
                location,
                list(details),
            )
        )
        return self

    def add_certificate(
        self,
        name: str,
        issuer: str,
        issue_date: str = "",
        expiry_date: str = "",
        credential_id: str = "",
        credential_url: str = "",
    ):
        certificate = Certificate(
            name, issuer, issue_date, expiry_date, credential_id, credential_url
        )
        self.resume.certificates.append(certificate)
        return self

    def add_work_experience(
        self,
        company: str,
        role: str,
        start_date: str = "",
        end_date: str = "",
        location: str = "",
        responsibilities: Iterable[str] = (),
    ):
        self.resume.work_experience.append(
            WorkExperience(
                company, role, start_date, end_date, location, list(responsibilities)
            )
        )
        return self

    def add_project(
        self,
        name: str,
        description: str = "",
        technologies: Iterable[str] = (),
        link: str = "",
        highlights: Iterable[str] = (),
    ):
        self.resume.projects.append(
            Project(name, description, list(technologies), link, list(highlights))
        )
        return self

    def add_award(
        self,
        title: str,
        issuer: str = "",
        date: str = "",
        description: str = "",
    ):
        self.resume.awards.append(Award(title, issuer, date, description))
        return self

    def add_publication(
        self,
        title: str,
        publisher: str = "",
        publication_date: str = "",
        url: str = "",
        description: str = "",
    ):
        self.resume.publications.append(
            Publication(title, publisher, publication_date, url, description)
        )
        return self

    def add_volunteer_experience(
        self,
        organization: str,
        role: str,
        start_date: str = "",
        end_date: str = "",
        location: str = "",
        responsibilities: Iterable[str] = (),
    ):
        self.resume.volunteer_experience.append(
            VolunteerExperience(
                organization,
                role,
                start_date,
                end_date,
                location,
                list(responsibilities),
            )
        )
        return self

    def add_languages(self, *languages: str):
        self.resume.languages.extend(language for language in languages if language)
        return self

    def add_interests(self, *interests: str):
        self.resume.interests.extend(interest for interest in interests if interest)
        return self

    def build(self) -> Resume:
        return self.resume

    def to_markdown(self) -> str:
        """Render the built resume as markdown."""
        return self.resume.to_markdown()
