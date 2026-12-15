from pyscript import document, when

grade9 = {"Breanne Chu Tan"}
grade10 = {"Isabelle Rivera", "Sofia Maglaya", "Maria Marquez"}
grade11 ={"Alexandrea Alquizola", "Alysia Gatpolintan", "Charina Marcelo", "Kaylie Manalansan", "Lara Mendoza", "Sharlette Elechosa", "Zia Manaloto"}

new_students = set()

def render_roster():
    master_set = grade9 | grade10 | grade11 | new_students
    
    total_count = len(master_set)
    
    formatted_students = ", ".join(sorted(master_set))
    
    output_div = document.querySelector("#OUTPUT")
    output_div.innerHTML = f"""
        <div class="alert alert-danger">
            <h5 class="alert-heading">total students: <span class="badge bg-danger">{total_count}</span></h5>
            <hr>
            <p class="mb-0"><strong>full student list:</strong><br>{formatted_students}</p>
        </div>
    """

@when("click", "#add-btn")
def add_student(event):
    first = document.querySelector("#firstname").value.strip()
    last = document.querySelector("#lastname").value.strip()
    
    if first or last:
        new_entry = f"{first} {last}".strip()
        new_students.add(new_entry)
    
    document.querySelector("#firstname").value = ""
    document.querySelector("#lastname").value = ""
    
    render_roster()

render_roster()