// Le wiki se lit sans ce fichier : il ajoute la recherche, le thème clair, les onglets et les boutons « Copier ».
const $ = (id) => document.getElementById(id);
const make = (tag, props = {}, ...children) => {
	const node = Object.assign(document.createElement(tag), props);
	node.append(...children);
	return node;
};

// Thème
$('theme').onclick = () => {
	const root = document.documentElement;
	const isLight = root.dataset.theme !== 'light';
	root.dataset.theme = isLight ? 'light' : 'dark';
	try { localStorage.theme = root.dataset.theme; } catch { /* sans stockage, le choix vaut pour la page */ }
};

// Sommaire, sur un petit écran
const side = $('side');
if (side) $('open').onclick = () => $('open').setAttribute('aria-expanded', side.classList.toggle('on'));
else $('open').remove();

// Recherche
const flat = (text) => text.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '');
let pages;
const load = () => pages ??= fetch('/recherche.json').then((answer) => answer.json()).then((list) => list.map((page) => ({ ...page, title: flat(page.t), text: flat(page.x) })));
const score = (page, words) => words.every((word) => (page.title + ' ' + page.text).includes(word)) ? words.filter((word) => page.title.includes(word)).length + 1 : 0;
const search = async () => {
	const words = flat($('q').value).split(/\s+/).filter(Boolean);
	if (words.length === 0) { $('hits').hidden = true; return; }
	const typed = $('q').value;
	const found = (await load()).map((page) => ({ page, points: score(page, words) })).filter((hit) => hit.points).sort((a, b) => b.points - a.points).slice(0, 8);
	if (typed !== $('q').value) return;
	$('hits').replaceChildren(...found.map(({ page }) => make('a', { href: `/${page.p}/` }, page.t, make('small', { textContent: page.s }))));
	if (found.length === 0) $('hits').append(make('p', { textContent: 'Aucune page trouvée.' }));
	$('hits').hidden = false;
};
$('q').onfocus = load;
$('q').oninput = search;
$('q').onkeydown = (event) => {
	if (event.key === 'Enter') $('hits').querySelector('a')?.click();
	if (event.key === 'Escape') { $('q').value = ''; $('hits').hidden = true; }
};
addEventListener('click', (event) => { if (!event.target.closest('.find')) $('hits').hidden = true; });
addEventListener('keydown', (event) => { if (event.key === '/' && !event.target.closest('input')) { event.preventDefault(); $('q').focus(); } });

// Bouton « Copier » de chaque commande
for (const block of document.querySelectorAll('article pre')) {
	const button = make('button', { textContent: 'Copier' });
	button.onclick = async () => {
		try { await navigator.clipboard.writeText(block.textContent.trim()); button.textContent = 'Copié'; } catch { button.textContent = 'Échec'; }
		setTimeout(() => { button.textContent = 'Copier'; }, 1500);
	};
	const frame = make('div', { className: 'code' });
	block.replaceWith(frame);
	frame.append(block, button);
}

// Onglets : un titre et ce qui le suit deviennent un choix
for (const group of document.querySelectorAll('.onglets')) {
	const tabs = [];
	for (const node of [...group.children]) {
		if (node.tagName === 'H3') tabs.push({ name: node.textContent, nodes: [] });
		else tabs.at(-1).nodes.push(node);
		if (node.tagName === 'H3') node.remove();
	}
	const buttons = tabs.map((tab) => make('button', { textContent: tab.name }));
	const show = (chosen) => tabs.forEach((tab, i) => {
		buttons[i].setAttribute('aria-pressed', i === chosen);
		for (const node of tab.nodes) node.hidden = i !== chosen;
	});
	buttons.forEach((button, i) => { button.onclick = () => show(i); });
	group.prepend(make('div', { className: 'choix' }, ...buttons));
	show(0);
}

// La télé de l'accueil
for (const button of document.querySelectorAll('#pick button')) {
	button.onclick = () => {
		$('screen').src = button.dataset.image;
		$('screen').alt = button.dataset.alt;
		for (const other of $('pick').children) other.setAttribute('aria-pressed', other === button);
	};
}
