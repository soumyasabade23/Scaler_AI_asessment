import uuid

def generate_sections(projects):
    standard_sections = ["To Do", "In Progress", "Review", "Done"]
    sections = []
    for project in projects:
        project_id = project[0]
        for pos, name in enumerate(standard_sections):
            section_id = str(uuid.uuid4())
            sections.append((section_id, project_id, name, pos))
    return sections
