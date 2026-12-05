// Contact form on the public start page -> POST /api/fleet/contact (the backend endpoint is not part of this repo).
(function () {
  var f = document.getElementById('cform');
  if (!f) return;
  var out = document.getElementById('cmsgout'), btn = document.getElementById('cbtn');
  var hint = out.textContent;
  function say(t, cls) { out.textContent = t; out.className = 'ct-out' + (cls ? ' ' + cls : ''); }
  f.addEventListener('submit', function (ev) {
    ev.preventDefault();
    var email = document.getElementById('cemail').value.trim();
    var msg = document.getElementById('cmsg').value.trim();
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) { say('Please enter a valid email so I can reply.', 'neg'); return; }
    if (!msg) { say('Write a few words first.', 'neg'); return; }
    btn.disabled = true; say('Sending…');
    fetch('/api/fleet/contact', {
      method: 'POST', credentials: 'same-origin',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        name: document.getElementById('cname').value.trim(), email: email, message: msg,
        website: f.querySelector('input[name=website]').value
      })
    }).then(function (r) {
      return r.json().catch(function () { return {}; }).then(function (j) {
        if (r.ok && j.ok !== false) { say('Thanks — message sent. I’ll reply by email.', 'pos'); f.reset(); }
        else if (r.status === 429) say('Too many tries — please wait a bit.', 'neg');
        else say('Didn’t go through. Check the email and try again.', 'neg');
      });
    }).catch(function () { say('Network error — try again later.', 'neg'); })
      .then(function () { btn.disabled = false; });
  });
  f.addEventListener('input', function () { if (out.classList.contains('neg')) say(hint); });
})();
