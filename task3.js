async function loadCoffee(){

    const res = await fetch("/coffee");
    const coffee = await res.json();

    let html="";

    coffee.forEach(c=>{

        html+=`
        <div class="card">
            <h2>${c.name}</h2>
            <p>Votes : ${c.votes}</p>
            <button onclick="vote(${c.id})">
            Vote
            </button>
        </div>
        `;
    });

    document.getElementById("coffeeList").innerHTML=html;
}

async function vote(id){

    await fetch(`/vote/${id}`,{
        method:"POST"
    });

    loadCoffee();
}

loadCoffee();