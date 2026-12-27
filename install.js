// The home-screen card, and the worker that keeps the site working without a connection.
{ const $ = i => document.getElementById(i), ua = navigator.userAgent, app = matchMedia('(display-mode: standalone)').matches || navigator.standalone === true,
    ios = /iP(hone|ad|od)/.test(ua) || (/Mac/.test(ua) && navigator.maxTouchPoints > 1);
  const say = t => { $('pw').hidden = false; $('pw').textContent = t; }, tip = app ? '' : ios ? ' نزّله على جهازك: Share وبعدين Add to Home Screen.' : ' نزّله على جهازك: من قايمة المتصفح اختار Install app أو Add to Home screen.';
  // Safari can erase a site's data after a week without a visit; the home-screen copy keeps its own, so ask for that first.
  let shut = false, ask; try { shut = !!localStorage.getItem('wbins'); } catch {}
  const card = (t, row, p, btn) => { if (app || shut) return; $('inst').textContent = t; $('insr').innerHTML = row; $('insp').textContent = p; $('insb').textContent = btn; $('insb').hidden = !btn; $('ins').hidden = false; };
  $('insx').onclick = () => { shut = true; $('ins').hidden = true; try { localStorage.setItem('wbins', '1'); } catch {} };
  $('insb').onclick = () => { $('ins').hidden = true; if (ask) ask.prompt(); ask = null; };
  addEventListener('beforeinstallprompt', e => { e.preventDefault(); ask = e; card('نزّله على جهازك', '', 'هيفتح من أيقونة زي أي تطبيق، ومن غير نت.', 'نزّله دلوقتي'); });
  addEventListener('appinstalled', () => { $('ins').hidden = true; });
  if (ios) card('ضيفه على الشاشة قبل ما تبدأ مذاكرة', '<span><svg viewBox="0 0 24 24"><path d="M12 15V3M8 6.5L12 3l4 3.5M7 10H5v11h14V10h-2"/></svg>Share</span><span><svg viewBox="0 0 24 24"><rect x="3.5" y="3.5" width="17" height="17" rx="4"/><path d="M12 8v8M8 12h8"/></svg>Add to Home Screen</span>', 'وذاكر من الأيقونة دايمًا. لو ذاكرت من المتصفح وسبت الموقع أسبوع، تقدّمك ممكن يتمسح.');
  if (navigator.storage && navigator.storage.persist) navigator.storage.persist().catch(() => {});
  if ('serviceWorker' in navigator) navigator.serviceWorker.register('sw.js').then(() => navigator.serviceWorker.ready).then(() => say('الموقع بقى شغال من غير نت.' + tip)).catch(() => { if (tip) say(tip.trim()); }); }
