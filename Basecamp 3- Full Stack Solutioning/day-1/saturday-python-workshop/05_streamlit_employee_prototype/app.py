import streamlit as st

st.set_page_config(page_title="Employee Prototype", layout="wide")
st.title("Employee Registration - UI Prototype")
st.caption("Saturday exercise: data is stored only in this browser session.")

# Initialize data once for this Streamlit browser session.  
if "employees" not in st.session_state:
    st.session_state.employees = [
        {"name": "Ananya", "department": "Engineering", "salary": 75000.0},
        {"name": "Rohan", "department": "Finance", "salary": 65000.0},
    ]

with st.form("employee_form"):
    st.subheader("Add an employee")
    left, right = st.columns(2)

    with left:
        name = st.text_input("Employee name")
        department = st.selectbox(
            "Department",
            ["Engineering", "HR", "Finance", "Sales"],
        )

    with right:
        salary = st.number_input(
            "Monthly salary",
            min_value=1.0,
            value=30000.0,
            step=1000.0,
        )

    submitted = st.form_submit_button("Add employee")

if submitted:
    if len(name.strip()) < 2:
        st.error("Enter a name with at least two characters.")
    elif salary <= 0:
        st.error("Salary must be greater than zero.")
    else:
        st.session_state.employees.append(
            {
                "name": name.strip(),
                "department": department,
                "salary": float(salary),
            }
        )
        st.success(f"Employee {name.strip()} added to this session.")

st.divider()
st.subheader("Employee list")

selected_department = st.selectbox(
    "Filter by department",
    ["All", "Engineering", "HR", "Finance", "Sales"],
)

visible_employees = st.session_state.employees
if selected_department != "All":
    visible_employees = [
        item
        for item in visible_employees
        if item["department"] == selected_department
    ]

st.metric("Employees displayed", len(visible_employees))
st.dataframe(visible_employees, use_container_width=True)