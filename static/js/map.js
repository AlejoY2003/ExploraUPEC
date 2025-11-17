
document.addEventListener('DOMContentLoaded', ()=>{
  const img = document.getElementById('mapa');
  const mapContainer = document.getElementById('mapa-container');
  const mapNaturalW = parseInt(img.dataset.naturalWidth,10) || img.naturalWidth || 2048;
  const mapNaturalH = parseInt(img.dataset.naturalHeight,10) || img.naturalHeight || 1162;
  const preview = document.createElement('div');
  preview.className = 'preview-box';
  preview.innerHTML = '<h3 id="pv-title"></h3><p id="pv-desc"></p>';
  document.body.appendChild(preview);

  function positionHotspots(){
    const rect = img.getBoundingClientRect();
    const scaleX = rect.width / mapNaturalW;
    const scaleY = rect.height / mapNaturalH;
    const hotspots = Array.from(document.querySelectorAll('.hotspot'));
    hotspots.forEach(h=>{
      const x = parseFloat(h.dataset.x) * scaleX;
      const y = parseFloat(h.dataset.y) * scaleY;
      // position relative to container: container's left/top
      const containerRect = mapContainer.getBoundingClientRect();
      const relLeft = (x) - (rect.left - containerRect.left);
      const relTop = (y) - (rect.top - containerRect.top);
      h.style.left = (relLeft) + 'px';
      h.style.top = (relTop) + 'px';
    });
  }

  function safePosition(){ try{ positionHotspots(); }catch(e){console.warn(e);} }
  window.addEventListener('resize', safePosition);
  window.addEventListener('scroll', safePosition);
  img.addEventListener('load', safePosition);
  safePosition();

  document.addEventListener('mouseover', function(ev){
    const h = ev.target.closest('.hotspot');
    if(h){
      const title = h.dataset.title || '';
      const desc = h.dataset.desc || '';
      document.getElementById('pv-title').textContent = title;
      document.getElementById('pv-desc').textContent = desc;
      preview.style.display = 'block';
      const r = h.getBoundingClientRect();
      const leftPos = (r.right + 12 + preview.offsetWidth < window.innerWidth) ? (r.right + 12) : (r.left - 12 - preview.offsetWidth);
      preview.style.left = leftPos + 'px';
      preview.style.top = (r.top) + 'px';
    }
  });

  document.addEventListener('mouseout', function(ev){
    const h = ev.target.closest('.hotspot');
    if(h){
      preview.style.display = 'none';
    }
  });

  document.addEventListener('click', function(ev){
    const h = ev.target.closest('.hotspot');
    if(h){
      const pid = h.dataset.pid;
      window.location.href = '/punto/' + pid;
    }
  });

});
