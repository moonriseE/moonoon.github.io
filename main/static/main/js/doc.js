
document.addEventListener('DOMContentLoaded', function () {
    const sidebar = document.getElementById('sidebar');
    const commandDetails = document.getElementById('command-details');
    const searchForm = document.getElementById('search-form');
    // Функция для загрузки данных команды
    function loadCommandDetails(commandId) {
        fetch(`/commands/${commandId}/`)
            .then(response => {
                if (!response.ok) {
                    throw new Error('Команда не найдена');
                }
                return response.json();
            })
            .then(data => {
                commandDetails.innerHTML = `
                    <h2>${data.name}</h2>
                    <p>${data.description}</p>
                    ${data.example ? `<pre>${data.example}</pre>` : ''}
                `;
            })
            .catch(error => {
                console.error('Ошибка:', error);
                commandDetails.innerHTML = `<p style="color: red;">${error.message}</p>`;
            });
    }
    // Обработка кликов на команды
    sidebar.addEventListener('click', function (event) {
        const command = event.target.closest('.command');
        if (command) {
            const commandId = command.getAttribute('data-command-id');
            loadCommandDetails(commandId);
        }
    });
    // Обработка поиска
    searchForm.addEventListener('submit', function (event) {
        event.preventDefault();
        const searchQuery = new FormData(searchForm).get('search');
        window.location.href = `/documentation/?search=${encodeURIComponent(searchQuery)}`;
    });
    // При загрузке страницы выбираем первую команду
    const firstCommand = sidebar.querySelector('.command');
    if (firstCommand) {
        const commandId = firstCommand.getAttribute('data-command-id');
        loadCommandDetails(commandId);
    }
});