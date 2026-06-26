// Load data when page opens
window.onload = function () {

    loadMembers();
    loadStats();

};

// ----------------------------
// Load Team Members
// ----------------------------

async function loadMembers() {

    const response = await fetch("/get_members");

    const members = await response.json();

    const tbody = document.getElementById("teamBody");

    tbody.innerHTML = "";

    members.forEach(member => {

        tbody.innerHTML += `

        <tr>

            <td><strong>${member.name}</strong></td>

            <td>${member.role}</td>

            <td>

                <span class="status ${member.available ? "available" : "busy"}">

                    ${member.available ? "🟢 Available" : "🟠 Busy"}

                </span>

            </td>

            <td>

                <label class="switch">

                    <input

                    type="checkbox"

                    ${member.available ? "checked" : ""}

                    onchange="toggleStatus(${member.id})">

                    <span class="slider"></span>

                </label>

            </td>

        </tr>

        `;

    });

}

// ----------------------------
// Toggle Status
// ----------------------------

async function toggleStatus(id){

    await fetch(`/toggle/${id}`,{

        method:"POST"

    });

    showToast("Status Updated Successfully");

    loadMembers();

    loadStats();

}

// ----------------------------
// Dashboard Statistics
// ----------------------------

async function loadStats(){

    const response = await fetch("/stats");

    const stats = await response.json();

    document.getElementById("totalMembers").innerHTML =
    stats.total;

    document.getElementById("availableMembers").innerHTML =
    stats.available;

    document.getElementById("busyMembers").innerHTML =
    stats.busy;

}

// ----------------------------
// Search Members
// ----------------------------

function searchMember(){

    const input =
    document.getElementById("search");

    const filter =
    input.value.toUpperCase();

    const table =
    document.getElementById("teamBody");

    const tr =
    table.getElementsByTagName("tr");

    for(let i=0;i<tr.length;i++){

        const td =
        tr[i].getElementsByTagName("td")[0];

        if(td){

            const text =
            td.textContent || td.innerText;

            tr[i].style.display =

            text.toUpperCase().indexOf(filter)>-1

            ? ""

            : "none";

        }

    }

}

// ----------------------------
// Toast
// ----------------------------

function showToast(message){

    const toast =
    document.getElementById("toast");

    toast.innerHTML = message;

    toast.classList.add("show");

    setTimeout(()=>{

        toast.classList.remove("show");

    },2000);

}