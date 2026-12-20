fetch('events.json')
  .then(r => r.json())
  .then(events => {
    const list = document.getElementById('list');
    list.innerHTML = events.map(e => `
      <article class="card">
        <div class="date">${e.date}</div>
        <h3>${e.title}</h3>
        <p class="loc">${e.location} · ${e.seats} seats</p>
        <button class="btn">Register</button>
      </article>`).join('');
  });
