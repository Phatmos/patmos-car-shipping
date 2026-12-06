(() => {
  let placesPromise;
  // Resolve data files next to this script, so autocomplete works on every page depth.
  const scriptBase = (document.currentScript && document.currentScript.src) ? new URL('.', document.currentScript.src).href : new URL('assets/', document.baseURI).href;
  const clean = value => value.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').trim();

  function loadPlaces() {
    if (!placesPromise) {
      const paths = Array.from({length: 6}, (_, index) => scriptBase + 'us-places-' + index + '.tsv');
      placesPromise = Promise.all(paths.map(async path => {
        const response = await fetch(path);
        if (!response.ok) throw new Error('Location data unavailable');
        return (await response.text()).split('\n').map(line => {
          const [city, state, codes] = line.split('\t');
          return {city, state, zips: codes.split(','), key: clean(city)};
        });
      })).then(chunks => chunks.flat()).catch(error => { placesPromise = null; throw error; });
    }
    return placesPromise;
  }

  function search(places, value) {
    const query = clean(value);
    if (/^\d{3,5}$/.test(query)) {
      const matches = prefix => places.flatMap(place => place.zips.filter(zip => zip.startsWith(prefix))
        .map(zip => ({...place, zip}))).sort((a, b) => a.zip.localeCompare(b.zip)).slice(0, 8);
      const exact = matches(query);
      // A partial ZIP can land in a gap. Offer valid ZIPs in the same three-digit area.
      return exact.length || query.length !== 4 ? exact : matches(query.slice(0, 3));
    }
    if (query.length < 2 || !/^[a-z]/.test(query)) return [];
    const [city, state] = query.split(',').map(part => part.trim());
    return places.filter(place => place.key.startsWith(city) && (!state || clean(place.state).startsWith(state)))
      .sort((a, b) => Number(b.key === city) - Number(a.key === city) || b.zips.length - a.zips.length ||
        a.key.localeCompare(b.key)).slice(0, 8);
  }

  async function resolve(value) {
    const query = clean(value);
    if (!query || !(/^\d{5}$/.test(query) || /^[a-z][a-z .'-]+$/.test(query))) return null;
    const places = await loadPlaces().catch(() => []);
    const exact = /^\d/.test(query) ? places.find(place => place.zips.includes(query)) :
      places.filter(place => place.key === query).sort((a, b) => b.zips.length - a.zips.length)[0];
    return exact || null;
  }

  window.patmosResolvePlace = resolve;
  const selectors = 'input[data-quote-location]';
  const states = new WeakMap();

  function stateFor(input) {
    if (!states.has(input)) states.set(input, {rows: [], index: -1, request: 0});
    return states.get(input);
  }

  function closeList(input) {
    const state = stateFor(input);
    state.request++;
    state.rows = [];
    state.index = -1;
    state.touch = null;
    const list = document.getElementById(input.getAttribute('aria-controls'));
    if (list) { list.hidden = true; list.replaceChildren(); }
    input.setAttribute('aria-expanded', 'false');
    input.removeAttribute('aria-activedescendant');
  }

  function choose(input, option) {
    if (!option) return;
    input.value = option.city + ', ' + option.state + (option.zip ? ' ' + option.zip : '');
    closeList(input);
    input.focus({preventScroll: true});
  }

  async function suggest(input) {
    closeList(input);
    const value = input.value.trim();
    if (!/^(?:\d{3,5}|[a-z].{1,})$/i.test(value)) return;
    const state = stateFor(input);
    const token = state.request;
    const places = await loadPlaces().catch(() => []);
    if (state.request !== token || document.activeElement !== input) return;
    const rows = search(places, value);
    const list = document.getElementById(input.getAttribute('aria-controls'));
    if (!list || !rows.length) return;
    state.rows = rows;
    list.replaceChildren(...rows.map((option, index) => {
      const item = document.createElement('div');
      item.id = list.id + '-option-' + index;
      item.className = 'patmos-place-option';
      item.setAttribute('role', 'option');
      item.setAttribute('aria-selected', 'false');
      const name = document.createElement('strong');
      name.textContent = option.city + ', ' + option.state;
      item.append(name);
      if (option.zip) {
        const zip = document.createElement('span');
        zip.textContent = option.zip;
        item.append(zip);
      }
      item.addEventListener('pointerdown', event => {
        if (event.pointerType === 'mouse') {
          event.preventDefault();
          return;
        }
        state.touch = {id: event.pointerId, x: event.clientX, y: event.clientY};
      });
      item.addEventListener('pointerup', event => {
        const touch = state.touch;
        if (!touch || touch.id !== event.pointerId) return;
        state.touch = null;
        if (Math.hypot(event.clientX - touch.x, event.clientY - touch.y) < 12) {
          event.preventDefault();
          choose(input, option);
        } else if (document.activeElement !== input) closeList(input);
      });
      item.addEventListener('pointercancel', () => {
        state.touch = null;
        if (document.activeElement !== input) closeList(input);
      });
      item.addEventListener('click', () => choose(input, option));
      return item;
    }));
    list.hidden = false;
    input.setAttribute('aria-expanded', 'true');
  }

  document.addEventListener('input', event => {
    if (event.target.matches(selectors)) suggest(event.target);
  });
  document.addEventListener('focusin', event => {
    if (event.target.matches(selectors)) loadPlaces().catch(() => {});
  });
  document.addEventListener('focusout', event => {
    if (event.target.matches(selectors) && !stateFor(event.target).touch) closeList(event.target);
  });
  document.addEventListener('keydown', event => {
    const input = event.target;
    if (!input.matches(selectors)) return;
    const state = stateFor(input);
    if (!state.rows.length) return;
    if (event.key === 'Escape') { event.preventDefault(); closeList(input); return; }
    if (event.key === 'Enter' && state.index >= 0) {
      event.preventDefault(); choose(input, state.rows[state.index]); return;
    }
    if (event.key !== 'ArrowDown' && event.key !== 'ArrowUp') return;
    event.preventDefault();
    const count = state.rows.length;
    state.index = state.index < 0 ? (event.key === 'ArrowDown' ? 0 : count - 1) :
      (state.index + (event.key === 'ArrowDown' ? 1 : -1) + count) % count;
    const list = document.getElementById(input.getAttribute('aria-controls'));
    [...list.children].forEach((item, index) => item.setAttribute('aria-selected', String(index === state.index)));
    const active = list.children[state.index];
    input.setAttribute('aria-activedescendant', active.id);
    if (active.offsetTop < list.scrollTop) list.scrollTop = active.offsetTop;
    if (active.offsetTop + active.offsetHeight > list.scrollTop + list.clientHeight) {
      list.scrollTop = active.offsetTop + active.offsetHeight - list.clientHeight;
    }
  });

  let quoteHome, opener;
  function openQuote(trigger, focusResult = false) {
    const dialog = document.getElementById('patmos-quote-dialog');
    const form = document.getElementById('patmos-quote');
    if (!dialog || !form || dialog.open) return;
    quoteHome = form.parentNode;
    opener = trigger;
    form.querySelectorAll(selectors).forEach(closeList);
    dialog.append(form);
    dialog.showModal();
    document.documentElement.classList.add('patmos-dialog-open');
    if (focusResult) dialog.querySelector('.patmos-dialog-close').focus();
    else form.elements.origin.focus({preventScroll: true});
  }
  window.patmosOpenQuote = openQuote;

  document.addEventListener('click', event => {
    const dialog = document.getElementById('patmos-quote-dialog');
    if (event.target === dialog || event.target.closest('.patmos-dialog-close')) {
      dialog.close();
      return;
    }
    const link = event.target.closest('a[href="#quote"]');
    if (!link || !dialog || !document.getElementById('patmos-quote') || link.getAttribute('aria-label')?.includes('home') || event.defaultPrevented ||
      event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    const form = document.getElementById('patmos-quote');
    // Route already entered: go straight back into the quote flow (it resumes at the saved step).
    if (form.elements.origin && form.elements.origin.value.trim() && form.elements.destination.value.trim()) {
      if (form.requestSubmit) form.requestSubmit(); else form.querySelector('button[type=submit]').click();
      return;
    }
    openQuote(link);
  });
  document.addEventListener('close', event => {
    if (event.target.id !== 'patmos-quote-dialog') return;
    const form = document.getElementById('patmos-quote');
    if (quoteHome && form) quoteHome.append(form);
    document.documentElement.classList.remove('patmos-dialog-open');
    opener?.focus({preventScroll: true});
  }, true);
})();
