document.addEventListener('DOMContentLoaded', function () {
  const taskInput = document.getElementById('taskInput');
  const addTaskBtn = document.getElementById('addTaskBtn');
  const taskList = document.getElementById('taskList');

  // Load tasks from local storage
  const tasks = JSON.parse(localStorage.getItem('tasks')) || [];
  tasks.forEach(addTaskToDOM);

  addTaskBtn.addEventListener('click', function () {
    const taskText = taskInput.value.trim();
    if (taskText !== '') {
      const task = {
        id: Date.now(),
        text: taskText,
      };
      tasks.push(task);
      localStorage.setItem('tasks', JSON.stringify(tasks));
      addTaskToDOM(task);
      taskInput.value = '';
    }
  });

  function addTaskToDOM(task) {
    const li = document.createElement('li');
    li.setAttribute('data-id', task.id);
    li.textContent = task.text;

    const editBtn = document.createElement('span');
    editBtn.textContent = 'Edit';
    editBtn.className = 'edit';
    editBtn.onclick = function () {
      const newText = prompt('Edit task', task.text);
      if (newText) {
        task.text = newText.trim();
        localStorage.setItem('tasks', JSON.stringify(tasks));
        li.firstChild.textContent = task.text;
      }
    };

    const deleteBtn = document.createElement('span');
    deleteBtn.textContent = 'Delete';
    deleteBtn.className = 'delete';
    deleteBtn.onclick = function () {
      const index = tasks.findIndex(t => t.id === task.id);
      tasks.splice(index, 1);
      localStorage.setItem('tasks', JSON.stringify(tasks));
      taskList.removeChild(li);
    };

    li.appendChild(editBtn);
    li.appendChild(deleteBtn);
    taskList.appendChild(li);
  }
});
