const theme = document.querySelector('#theme');
const system = matchMedia('(prefers-color-scheme: dark)');
let preference;
try { preference = localStorage.getItem('profile-theme'); } catch {}

function applyTheme() {
  const dark = preference ? preference === 'dark' : system.matches;
  document.documentElement.style.colorScheme = dark ? 'dark' : 'light';
  theme.textContent = dark ? '☀' : '☾';
  theme.setAttribute('aria-label', dark ? 'ライトモードに変更' : 'ダークモードに変更');
}
theme.hidden = false;
theme.onclick = () => {
  preference = document.documentElement.style.colorScheme === 'dark' ? 'light' : 'dark';
  try { localStorage.setItem('profile-theme', preference); } catch {}
  applyTheme();
};
applyTheme();
system.addEventListener('change', applyTheme);

const search = document.querySelector('.search');
const input = search.querySelector('input');
const clearSearch = search.querySelector('button');
clearSearch.onclick = () => {
  input.value = '';
  input.dispatchEvent(new Event('input'));
  input.focus();
};
const items = document.querySelectorAll('#articles li, #talks li');
function filter() {
  const term = input.value.trim().toLowerCase();
  clearSearch.hidden = !term;
  let count = 0;
  for (const item of items) {
    item.hidden = !item.textContent.toLowerCase().includes(term);
    if (!item.hidden) count++;
  }
  for (const heading of document.querySelectorAll('#articles h3')) {
    const list = heading.nextElementSibling;
    heading.hidden = list?.tagName === 'UL' && !list.querySelector('li:not([hidden])');
  }
  search.querySelector('output').textContent = count + ' / ' + items.length + '件';
}
search.hidden = false;
input.addEventListener('input', filter);
filter();

function progress() {
  const height = document.documentElement.scrollHeight - innerHeight;
  document.querySelector('#progress').style.width = (height > 0 ? scrollY / height * 100 : 0) + '%';
}
function updatePage() {
  const target = document.getElementById(location.hash.slice(1));
  const page = target?.closest('article')?.id || 'resume';
  for (const link of document.querySelectorAll('nav a')) {
    if (link.hash === '#' + page) link.setAttribute('aria-current', 'page');
    else link.removeAttribute('aria-current');
  }
  if (target?.tagName === 'ARTICLE') window.scrollTo(0, 0);
  if (target?.tagName === 'SECTION') target.scrollIntoView();
  progress();
}
addEventListener('hashchange', updatePage);
addEventListener('scroll', progress, {passive: true});
addEventListener('resize', progress);
input.addEventListener('input', progress);
updatePage();

// Play the chart once, when the reader reaches it.
if ('IntersectionObserver' in window && matchMedia('(prefers-reduced-motion: no-preference)').matches) {
  const observer = new IntersectionObserver(entries => {
    for (const entry of entries) {
      if (entry.isIntersecting) {
        entry.target.classList.add('visible');
        observer.unobserve(entry.target);
      }
    }
  });
  document.querySelectorAll('.chart').forEach(chart => observer.observe(chart));
}
