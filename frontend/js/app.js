fetch('/api/posts')
  .then(res => res.json())
  .then(data => {
    const div = document.getElementById('posts');
    data.forEach(post => {
      div.innerHTML += `
        <h2>${post.title}</h2>
        <p>${post.content}</p>
        <button onclick="deletar(${post.id})">Excluir</button>
      `;
    });
  });

function deletar(id) {
  fetch('/api/posts/' + id, { method: 'DELETE' })
    .then(() => location.reload());
}