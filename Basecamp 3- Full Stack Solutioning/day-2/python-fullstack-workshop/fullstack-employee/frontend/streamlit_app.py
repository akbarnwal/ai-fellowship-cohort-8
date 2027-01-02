import streamlit as st

from api_client import APIError, add_employee, get_employees, remove_employee

st.set_page_config(page_title="Employee Management", layout="wide")
st.title("Employee Management Portal")
st.caption("Streamlit frontend connected to a FastAPI backend")

# -------------------------
# Create employee form
# -------------------------
with st.form("create_employee_form", clear_on_submit=True):
    st.subheader("Register a new employee")
    left, right = st.columns(2)

    with left:
        name = st.text_input("Employee name")
        department = st.selectbox(
            "Department",
            ["Engineering", "HR", "Finance", "Sales","AI"],
        )

    with right:
        salary = st.number_input(
            "Monthly salary",
            min_value=1.0,
            value=30000.0,
            step=1000.0,
        )

    submitted = st.form_submit_button("Save employee")

if submitted:
    if len(name.strip()) < 2:
        st.error("Enter a name with at least two characters.")
    elif salary > 100000:
        st.error("Amount should less than or equal to the 100000")    
    else:
        new_employee = {
            "name": name.strip(),
            "department": department,
            "salary": float(salary),
        }

        try:
            created = add_employee(new_employee)
            st.success(f"Employee {created['name']} saved. ID: {created['id']}")
        except APIError as exc:
            st.error(str(exc))

st.divider()

# -------------------------
# Search and list employees
# -------------------------
st.subheader("Employee directory")
search_text = st.text_input("Search by employee name or department")

try:
    employees = get_employees(search_text.strip() or None)

    col1, col2 = st.columns(2)
    col1.metric("Employees found", len(employees))

    if employees:
        total_salary = sum(item["salary"] for item in employees)
        col2.metric("Total monthly salary", f"{total_salary:,.2f}")
        st.dataframe(employees, use_container_width=True)

        # -------------------------
        # Delete employee
        # -------------------------
        st.subheader("Remove an employee")
        employee_options = {
            f"{item['id']} - {item['name']} ({item['department']})": item["id"]
            for item in employees
        }

        with st.form("delete_employee_form"):
            selected_label = st.selectbox(
                "Choose an employee",
                options=list(employee_options.keys()),
            )
            delete_submitted = st.form_submit_button("Delete selected employee")

        if delete_submitted:
            selected_id = employee_options[selected_label]
            try:
                remove_employee(selected_id)
                st.success(f"Employee ID {selected_id} deleted.")
                st.rerun()
            except APIError as exc:
                st.error(str(exc))
    else:
        st.info("No employees match this search.")

except APIError as exc:
    st.error(str(exc))
    st.info("Start the FastAPI backend in another terminal and refresh this page.")