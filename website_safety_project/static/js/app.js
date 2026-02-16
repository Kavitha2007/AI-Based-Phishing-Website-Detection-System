document.getElementById('checkBtn').addEventListener('click', async () => {
  const url = document.getElementById('urlInput').value.trim();
  const resDiv = document.getElementById('result');
  const openArea = document.getElementById('openArea');
  openArea.innerHTML = '';
  
  if (!url) {
    resDiv.textContent = 'Please enter a URL.';
    return;
  }

  resDiv.textContent = 'Checking...';
  
  try {
    const resp = await fetch('/api/check', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ url })
    });
    
    const data = await resp.json();
    
    if (data.error) {
      resDiv.textContent = data.error;
      return;
    }

    const pred = data.prediction;
    const confPercent = (data.confidence * 100).toFixed(2); // convert to percentage
    
    if (pred === 'Safe') {
      resDiv.innerHTML = `<span class="safe">✅ Safe (Confidence: ${confPercent}%)</span>`;
      
      const a = document.createElement('a');
      a.className = 'open-link';
      a.textContent = 'Open Website';
      a.href = url.startsWith('http') ? url : 'http://' + url;
      a.target = '_blank';
      a.rel = 'noopener';
      openArea.appendChild(a);
    } else {
      resDiv.innerHTML = `<span class="mal">❌ Malicious (Confidence: ${confPercent}%)</span>`;
    }

  } catch (e) {
    resDiv.textContent = 'Error checking URL: ' + e;
  }
});
