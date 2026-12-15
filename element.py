from pyscript import document, when

non_metals = {
    "H": {"name": "hydrogen", "atomic_number": 1, "atomic_mass": "1.008"},
    "C": {"name": "carbon", "atomic_number": 6, "atomic_mass": "12.011"},
    "N": {"name": "nitrogen", "atomic_number": 7, "atomic_mass": "14.007"},
    "O": {"name": "oxygen", "atomic_number": 8, "atomic_mass": "15.999"},
    "F": {"name": "fluorine", "atomic_number": 9, "atomic_mass": "18.998"},
    "P": {"name": "phosphorus", "atomic_number": 15, "atomic_mass": "30.974"},
    "S": {"name": "sulfur", "atomic_number": 16, "atomic_mass": "32.06"},
    "Cl": {"name": "chlorine", "atomic_number": 17, "atomic_mass": "35.45"},
    "Se": {"name": "selenium", "atomic_number": 34, "atomic_mass": "78.971"},
    "Br": {"name": "bromine", "atomic_number": 35, "atomic_mass": "79.904"},
    "I": {"name": "iodine", "atomic_number": 53, "atomic_mass": "126.90"},
}


@when("click", "#add-btn")
def search_element(event=None):
    input_el = document.querySelector("#symbolInput")
    output_el = document.querySelector("#OUTPUT")

    symbol = (input_el.value or "").strip()
    if not symbol:
        output_el.innerHTML = '<div class="alert alert-danger">please enter an element symbol.</div>'
        return

    if len(symbol) == 1:
        formatted_symbol = symbol.upper()
    elif len(symbol) == 2:
        formatted_symbol = symbol.capitalize()
    else:
        formatted_symbol = symbol

    element = non_metals.get(formatted_symbol)

    if element:
        output_el.innerHTML = f"""
            <div class="alert alert-danger">
                <strong>{element["name"]} ({formatted_symbol})</strong><br>
                atomic number: {element["atomic_number"]}<br>
                atomic mass: {element["atomic_mass"]}
            </div>
        """
    else:
        output_el.innerHTML = (
            f'<div class="alert alert-danger">Element "{symbol}" does not exist in the non-metals list.</div>'
        )