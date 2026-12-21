'use strict';
function syncSection() {
  const id = location.hash.slice(1);
  const section = document.getElementById(id);
  document.querySelector('.lang').hash = section?.matches('section[id^="p"]') ? id : '';
}
syncSection();
window.addEventListener('hashchange', syncSection);
