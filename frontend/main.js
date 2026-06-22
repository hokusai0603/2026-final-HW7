import './style.css'

document.addEventListener('DOMContentLoaded', () => {
  const form = document.getElementById('npcForm');
  const loading = document.getElementById('loading');
  const resultPanel = document.getElementById('resultPanel');
  
  const API_URL = 'http://localhost:8000/api/generate';

  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const world = document.getElementById('world').value;
    const role = document.getElementById('role').value;
    
    // UI states
    loading.classList.remove('hidden');
    resultPanel.classList.add('hidden');
    const btnText = form.querySelector('.btn-text');
    btnText.textContent = 'GENERATING...';
    form.querySelector('button').disabled = true;

    try {
      const response = await fetch(API_URL, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ world, role })
      });

      if (!response.ok) {
        const errData = await response.json().catch(() => ({}));
        const detail = errData.detail || response.statusText;
        throw new Error(`API Error: ${detail}`);
      }

      const data = await response.json();
      
      // Populate UI
      document.getElementById('npcImage').src = data.image_url;
      document.getElementById('npcName').textContent = data.name;
      document.getElementById('npcBackground').textContent = data.background;
      document.getElementById('npcVisualPrompt').textContent = data.visual_prompt;
      document.getElementById('npcDialogueTree').textContent = JSON.stringify(data.dialogue_tree, null, 2);
      
      // Show result
      resultPanel.classList.remove('hidden');
      
      // Scroll to result
      resultPanel.scrollIntoView({ behavior: 'smooth' });

    } catch (error) {
      console.error(error);
      alert('Generation failed. Make sure the backend (Ollama & FastAPI) is running. Error: ' + error.message);
    } finally {
      loading.classList.add('hidden');
      btnText.textContent = 'INITIALIZE_GENERATION';
      form.querySelector('button').disabled = false;
    }
  });
});
