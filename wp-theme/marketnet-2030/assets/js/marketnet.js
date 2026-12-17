(function(){
  'use strict';

  // 1. Live Business Status (Asia/Jerusalem: Sun-Thu 09:00-17:00)
  function updateLiveStatus(){
    var els = document.querySelectorAll('.mn-live-status');
    if(!els.length) return;
    var isOpen = false;
    try {
      var now = new Date();
      var parts = new Intl.DateTimeFormat('en-US', {
        timeZone: 'Asia/Jerusalem', weekday: 'short', hour: '2-digit', hour12: false
      }).formatToParts(now);
      var wd = '', hr = 0;
      parts.forEach(function(p){
        if(p.type === 'weekday') wd = p.value;
        if(p.type === 'hour') hr = parseInt(p.value, 10);
      });
      var workDays = { Sun:1, Mon:1, Tue:1, Wed:1, Thu:1 };
      isOpen = !!workDays[wd] && hr >= 9 && hr < 17;
    } catch(e) { isOpen = false; }
    els.forEach(function(el){
      var txt = el.querySelector('.mn-live-text');
      if(!txt) return;
      el.classList.toggle('is-closed', !isOpen);
      txt.textContent = isOpen ? el.getAttribute('data-open') : el.getAttribute('data-closed');
    });
  }

  // 2. Native IS-5568 Accessibility Panel
  function initA11y(){
    var root = document.documentElement;
    var key = 'mn_a11y_v1';
    var state = {};
    try { state = JSON.parse(localStorage.getItem(key) || '{}'); } catch(e) { state = {}; }
    function apply(){
      ['lg','hc','links','font','nomotion'].forEach(function(k){
        root.classList.toggle('mn-a11y-' + k, !!state[k]);
        document.querySelectorAll('.mn-a11y-opt[data-a11y="' + k + '"]').forEach(function(b){
          b.setAttribute('aria-pressed', state[k] ? 'true' : 'false');
        });
      });
      try { localStorage.setItem(key, JSON.stringify(state)); } catch(e){}
    }
    apply();

    document.querySelectorAll('.mn-a11y').forEach(function(wrap){
      var btn = wrap.querySelector('.mn-a11y-btn');
      var panel = wrap.querySelector('.mn-a11y-panel');
      var close = wrap.querySelector('.mn-a11y-close');
      if(!btn || !panel) return;
      function setOpen(open){
        panel.hidden = !open;
        btn.setAttribute('aria-expanded', open ? 'true' : 'false');
      }
      btn.addEventListener('click', function(){ setOpen(panel.hidden); });
      if(close) close.addEventListener('click', function(){ setOpen(false); btn.focus(); });
      panel.querySelectorAll('.mn-a11y-opt').forEach(function(opt){
        opt.addEventListener('click', function(){
          var k = opt.getAttribute('data-a11y');
          if(k === 'reset'){ state = {}; } else { state[k] = !state[k]; }
          apply();
        });
      });
      document.addEventListener('keydown', function(ev){
        if(ev.key === 'Escape' && !panel.hidden){ setOpen(false); btn.focus(); }
      });
    });
  }

  // 3. Quote / Bulk Order Modal (<dialog>)
  function initModal(){
    var dlg = document.getElementById('mn-quote-dialog');
    if(!dlg) return;
    var deptSelect = dlg.querySelector('select[name="department"]');
    function openModal(dept){
      if(dept && deptSelect){
        Array.prototype.forEach.call(deptSelect.options, function(o){
          if(o.value === dept || o.text === dept) deptSelect.value = o.value;
        });
      }
      if(typeof dlg.showModal === 'function'){ dlg.showModal(); } else { dlg.setAttribute('open',''); }
    }
    document.addEventListener('click', function(ev){
      var trg = ev.target.closest('.mn-open-quote, [data-mn-quote], a[href="#quote"]');
      if(trg){
        ev.preventDefault();
        openModal(trg.getAttribute('data-mn-quote') || '');
      }
    });
    var closeBtn = dlg.querySelector('.mn-dialog-close');
    if(closeBtn){
      closeBtn.addEventListener('click', function(){
        if(typeof dlg.close === 'function'){ dlg.close(); } else { dlg.removeAttribute('open'); }
      });
    }
  }

  // 4. Secure REST Lead Forms (Amendment 13 compliant)
  function initForms(){
    document.querySelectorAll('form.mn-lead-form').forEach(function(form){
      form.addEventListener('submit', function(ev){
        ev.preventDefault();
        var status = form.querySelector('.mn-form-status');
        var btn = form.querySelector('button[type="submit"]');
        var endpoint = form.getAttribute('data-endpoint') || '/wp-json/marketnet-sovereign/v1/lead';
        var fd = new FormData(form);
        var payload = {
          name: (fd.get('name') || '').toString().trim(),
          email: (fd.get('email') || '').toString().trim(),
          department: (fd.get('department') || '').toString().trim(),
          message: (fd.get('message') || '').toString().trim(),
          consent: !!fd.get('consent'),
          website: (fd.get('website') || '').toString(),
          source_url: window.location.href
        };
        if(status){ status.className = 'mn-form-status'; status.textContent = 'שולח פנייה...'; }
        if(btn) btn.disabled = true;
        fetch(endpoint, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(payload)
        }).then(function(r){ return r.json().then(function(j){ return { ok: r.ok, body: j }; }); })
        .then(function(res){
          if(res.ok && res.body && res.body.ok){
            if(status){ status.className = 'mn-form-status is-ok'; status.textContent = res.body.message || 'הפנייה התקבלה בהצלחה. נחזור אליכם בהקדם.'; }
            form.reset();
          } else {
            if(status){ status.className = 'mn-form-status is-err'; status.textContent = (res.body && res.body.message) || 'אירעה שגיאה. ניתן לפנות ישירות אל office@marketnet.co.il או 072-3951709.'; }
          }
        }).catch(function(){
          if(status){ status.className = 'mn-form-status is-err'; status.textContent = 'תקלת תקשורת. ניתן לפנות ישירות אל office@marketnet.co.il או 072-3951709.'; }
        }).finally(function(){
          if(btn) btn.disabled = false;
        });
      });
    });
  }

  document.addEventListener('DOMContentLoaded', function(){
    updateLiveStatus();
    initA11y();
    initModal();
    initForms();
  });
})();
