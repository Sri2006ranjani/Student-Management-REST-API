
const apiKeyInput = document.getElementById("apiKey");
const studentForm = document.getElementById("studentForm");
const studentTable = document.getElementById("studentTable");
const message = document.getElementById("message");

let editingId = null;

// Display messages
function showMessage(text, isError = false) {
    message.textContent = text;
    message.style.color = isError ? "red" : "green";
}

// API request helper
async function apiRequest(url, method = "GET", data = null) {
    const apiKey = apiKeyInput.value.trim();

    const options = {
        method: method,
        headers: {
            "X-API-Key": apiKey,
            "Content-Type": "application/json"
        }
    };

    if (data !== null) {
        options.body = JSON.stringify(data);
    }

    const response = await fetch(url, options);

    const result = await response.json();

    if (!response.ok) {
        throw new Error(result.error || result.message || "Request failed");
    }

    return result;
}

// Load student records
async function loadStudents() {
    try {
        const students = await apiRequest("/students");

        studentTable.innerHTML = "";

        document.getElementById("totalStudents").textContent = students.length;

        students.forEach(student => {
            const row = document.createElement("tr");

            [student.id, student.name, student.department, student.marks]
                .forEach(value => {
                    const cell = document.createElement("td");
                    cell.textContent = value;
                    row.appendChild(cell);
                });

            const actions = document.createElement("td");

            const editButton = document.createElement("button");
            editButton.textContent = "Edit";
            editButton.addEventListener("click", () => editStudent(student));

            const deleteButton = document.createElement("button");
            deleteButton.textContent = "Delete";
            deleteButton.addEventListener("click", () => deleteStudent(student.id));

            actions.appendChild(editButton);
            actions.appendChild(deleteButton);
            row.appendChild(actions);

            studentTable.appendChild(row);
        });

        showMessage("Student records loaded successfully!");

    } catch (error) {
        showMessage(error.message, true);
    }
}

// Add or update student
studentForm.addEventListener("submit", async function(event) {
    event.preventDefault();

    const student = {
        name: document.getElementById("name").value.trim(),
        department: document.getElementById("department").value.trim(),
        marks: Number(document.getElementById("marks").value)
    };

    try {
        if (editingId === null) {
            await apiRequest("/students", "POST", student);
            showMessage("Student added successfully!");
        } else {
            await apiRequest(`/students/${editingId}`, "PUT", student);
            showMessage("Student updated successfully!");
        }

        studentForm.reset();
        editingId = null;

        document.getElementById("formTitle").textContent = "Add New Student";
        document.getElementById("submitButton").textContent = "Add Student";
        document.getElementById("cancelButton").hidden = true;

        await loadStudents();

    } catch (error) {
        showMessage(error.message, true);
    }
});

// Edit student
function editStudent(student) {
    editingId = student.id;

    document.getElementById("name").value = student.name;
    document.getElementById("department").value = student.department;
    document.getElementById("marks").value = student.marks;

    document.getElementById("formTitle").textContent = "Update Student";
    document.getElementById("submitButton").textContent = "Update Student";
    document.getElementById("cancelButton").hidden = false;

    showMessage("You are editing student ID " + student.id);
}

// Delete student
async function deleteStudent(id) {
    if (!confirm("Are you sure you want to delete this student?")) {
        return;
    }

    try {
        await apiRequest(`/students/${id}`, "DELETE");
        showMessage("Student deleted successfully!");
        await loadStudents();

    } catch (error) {
        showMessage(error.message, true);
    }
}

// Cancel editing
document.getElementById("cancelButton").addEventListener("click", function() {
    studentForm.reset();
    editingId = null;

    document.getElementById("formTitle").textContent = "Add New Student";
    document.getElementById("submitButton").textContent = "Add Student";
    this.hidden = true;

    showMessage("Editing cancelled.");
});

// Load button
document.getElementById("loadButton").addEventListener("click", loadStudents);
