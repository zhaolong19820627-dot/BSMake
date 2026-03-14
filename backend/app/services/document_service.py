from io import BytesIO
from tempfile import NamedTemporaryFile

import pypandoc
from docx import Document as DocxDocument

from app.models.project import Project


class DocumentService:
    def generate_docx(self, project: Project, sections: list[tuple[str, str]]) -> bytes:
        doc = DocxDocument()
        doc.add_heading(project.project_name, level=0)
        doc.add_paragraph(f"招标单位：{project.tender_company}")
        doc.add_paragraph("\n")

        doc.add_heading("目录", level=1)
        for index, (title, _) in enumerate(sections, start=1):
            doc.add_paragraph(f"{index}. {title}")

        for title, content in sections:
            doc.add_page_break()
            doc.add_heading(title, level=1)
            for line in content.split("\n"):
                if line.strip():
                    doc.add_paragraph(line.strip())

        output = BytesIO()
        doc.save(output)
        return output.getvalue()

    def convert_docx_to_pdf(self, docx_data: bytes) -> bytes:
        with (
            NamedTemporaryFile(suffix=".docx") as input_file,
            NamedTemporaryFile(suffix=".pdf") as output_file,
        ):
            input_file.write(docx_data)
            input_file.flush()
            pypandoc.convert_file(input_file.name, "pdf", outputfile=output_file.name)
            output_file.seek(0)
            return output_file.read()
