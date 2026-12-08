let chart;
const $ = id => document.getElementById(id);
async function loadDashboard(){
  const [summaryRes, eventsRes] = await Promise.all([
    fetch('/api/dashboard/summary'),
    fetch('/api/events?limit=100' + ($('severityFilter').value ? '&severity='+encodeURIComponent($('severityFilter').value) : ''))
  ]);
  const summary = await summaryRes.json(), events = await eventsRes.json();
  $('total').textContent = summary.total_events;
  $('critical').textContent = summary.severity.Critical || 0;
  $('high').textContent = summary.severity.High || 0;
  $('medium').textContent = summary.severity.Medium || 0;
  const labels = ['Critical','High','Medium','Low'];
  const values = labels.map(x => summary.severity[x] || 0);
  if(chart) chart.destroy();
  chart = new Chart($('severityChart'), {type:'doughnut',data:{labels,datasets:[{data:values}]},options:{plugins:{legend:{labels:{color:'#dce6f2'}}}}});
  $('topIps').innerHTML = summary.top_ips.length ? summary.top_ips.map(x=>`<div class="ip-row"><span>${escapeHtml(x.ip)}</span><strong>${x.count} events</strong></div>`).join('') : 'No data yet';
  $('eventRows').innerHTML = events.length ? events.map(e=>`<tr><td>${new Date(e.timestamp+'Z').toLocaleString()}</td><td><span class="pill ${e.severity}">${e.severity}</span></td><td>${escapeHtml(e.event_type)}</td><td>${escapeHtml(e.source_ip)}</td><td>${escapeHtml(e.username)}</td><td>${escapeHtml(e.message)}</td></tr>`).join('') : '<tr><td colspan="6" class="empty">No matching events.</td></tr>';
}
function escapeHtml(value){return String(value).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));}
$('uploadForm').addEventListener('submit', async e=>{
  e.preventDefault(); const file=$('logFile').files[0]; if(!file)return;
  const form=new FormData(); form.append('file',file); $('uploadMessage').textContent='Analyzing...';
  try{const res=await fetch('/api/ingest',{method:'POST',body:form});const data=await res.json();if(!res.ok)throw new Error(data.detail||'Upload failed');
    $('uploadMessage').textContent=`Accepted ${data.accepted}, skipped ${data.skipped}; ${data.alerts} alert indicators identified.`;await loadDashboard();
  }catch(err){$('uploadMessage').textContent=err.message;}
});
$('refresh').addEventListener('click',loadDashboard);$('severityFilter').addEventListener('change',loadDashboard);
loadDashboard().catch(()=>{$('uploadMessage').textContent='Could not load dashboard. Check that the API server is running.';});
