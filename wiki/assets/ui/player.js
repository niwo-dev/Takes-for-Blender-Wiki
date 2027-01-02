/* Plays a kit how-to or tour. The timeline (data-tl) holds times and node ids only;
   every position is measured here, from the element each id names, so the
   pointer follows the layout the stylesheet gives. seek(t) sets the whole
   picture for a time and keeps no state between calls, except which picture
   it last showed, the moment last drawn and what it last brought into
   sight. A change of picture is announced as a 'howto-picture' event on the
   player, so a page can follow the story.

   A tour (a timeline with points) has one picture: the pointer goes from part
   to part and leaves a numbered mark on each. Where the page holds a list
   .ui-notes with it, a tooltip above each number shows the list's entry. It comes
   back under the mouse, and a click keeps it until the next click. A number in the page's text
   frames its part.

   A player in a page of text (a tour, or a how-to marked is-page) plays when
   it comes into view. */
(function () {
  function ease(p) { return p < 0.5 ? 4 * p * p * p : 1 - Math.pow(-2 * p + 2, 3) / 2; }
  function out(p) { return 1 - Math.pow(1 - p, 3); }

  function init(root, hold) {
    // a page that loads the script again must not start a player twice
    if (root.tksHowto) return;
    var tl = JSON.parse(root.getAttribute('data-tl'));
    var view = root.querySelector('.howto-view');
    var frames = [].slice.call(view.querySelectorAll('.hf'));
    var menus = [].slice.call(view.querySelectorAll('.hm'));
    var ptr = view.querySelector('.pointer');
    var ring = view.querySelector('.ring');
    var keys = view.querySelector('.keys');
    var cover = view.querySelector('.veil'), again = view.querySelector('.again');
    var unit = parseFloat(getComputedStyle(root).getPropertyValue('--unit'));
    var nodes = {};
    frames.concat(menus).forEach(function (layer) {
      var map = {};
      [].forEach.call(layer.querySelectorAll('[data-node]'), function (el) {
        map[el.getAttribute('data-node')] = el;
      });
      nodes[layer.id] = map;
    });
    var rows = [].slice.call(view.querySelectorAll('.el-list-row'));
    var firstActive = rows.map(function (r) { return r.classList.contains('is-active'); });
    var lit = [];
    var raf = 0, late = 0, shown = 0;
    // where a pause (a chosen step, back, next) left the story, for the play button to resume
    // from; null when the story is not paused
    var resume = null, announced = -1;
    var tour = !!tl.points;
    var inPage = tour || root.classList.contains('is-page');
    var marks = [].slice.call(view.querySelectorAll('.tour-mark'));
    var frame = view.querySelector('.tour-frame');
    // the number the reader points at, what was last brought into sight and
    // the moment last drawn (it comes into sight as the pointer sets off)
    var pointed = 0, revealed = -1, last = 0, watch = null, touched = false;
    // what the page's list says of each number, the tooltip that shows it, the
    // number the reader clicked and whether the one pointed at is in the picture
    var notes = [], tip = null, opened = -1, onPicture = false;
    var calm = !!window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

    function target(i) {
      if (tour) return view.querySelector('[data-node="' + tl.targets[i] + '"]');
      return nodes[tl.targets[i].layer][tl.targets[i].node];
    }
    function origin() { return view.getBoundingClientRect(); }
    function centre(i) {
      var b = target(i).getBoundingClientRect(), v = origin();
      return [b.left - v.left + Math.min(b.width / 2, 6 * unit), b.top - v.top + b.height / 2];
    }
    // what reaches past the right or the lower edge gives the box of the picture
    // a scroll bar, so the pointer, the ring and the keys stay inside it
    function edge() { return [view.offsetWidth, Math.max(view.offsetHeight, view.parentNode.clientHeight)]; }
    // the middle of a part, or as near to it as the whole pointer has room
    // for, and never off the part
    function aim(i) {
      var c = centre(i), b = target(i).getBoundingClientRect(), v = origin(), e = edge();
      return [Math.max(b.left - v.left, Math.min(c[0], e[0] - ptr.offsetWidth)),
              Math.max(b.top - v.top, Math.min(c[1], e[1] - ptr.offsetHeight))];
    }
    // a menu opens under the button that opens it, at the pointer when the
    // click was a right click, and beside the row of a menu that opens it,
    // turned to the row's other side where that leaves the view. In the order
    // they open: a menu's row is measured where its own menu has been put
    function placeMenus() {
      var v = origin();
      menus.forEach(function (m, k) {
        var from = tl.menu_at[k], at = nodes[from.layer][from.node].getBoundingClientRect();
        var x = at.left - v.left, y = at.bottom - v.top, c;
        if (from.at === 'pointer') { c = centre(tl.menu_steps[k]); x = c[0]; y = c[1]; }
        if (from.at === 'beside') {
          x = at.right - v.left;
          y = at.top - v.top;
          if (x + m.offsetWidth > v.width) x = at.left - v.left - m.offsetWidth;
        }
        m.style.left = Math.max(0, Math.min(x, v.width - m.offsetWidth)) + 'px';
        m.style.top = y + 'px';
      });
    }
    // the view keeps the size of its first picture, and a later one can be
    // taller or shorter: the veil and its button go by the picture shown
    function fitCover(picture) {
      var w = picture.offsetWidth, h = picture.offsetHeight;
      cover.style.width = w + 'px';
      cover.style.height = h + 'px';
      again.style.left = w / 2 + 'px';
      again.style.top = h / 2 + 'px';
    }
    function inside(t, a, b) { return t >= a && t < b; }
    function light(el, name) { el.classList.add(name); lit.push([el, name]); }
    function movePointer(t) {
      var x = view.offsetWidth - 6 * unit, y = view.offsetHeight - 4 * unit;
      tl.moves.forEach(function (mv, k) {
        if (t < mv[0]) return;
        var a = k === 0 ? [view.offsetWidth - 6 * unit, view.offsetHeight - 4 * unit] : aim(k - 1);
        var b = aim(k);
        var p = t >= mv[1] ? 1 : ease((t - mv[0]) / (mv[1] - mv[0]));
        x = a[0] + (b[0] - a[0]) * p;
        y = a[1] + (b[1] - a[1]) * p;
      });
      ptr.style.transform = 'translate(' + x + 'px,' + y + 'px)';
    }
    function count(t) {
      shown = 0;
      tl.ends.forEach(function (e, k) { if (t >= e) shown = k + 1; });
    }
    function within(el) {
      var b = el.getBoundingClientRect(), v = origin();
      return { x: b.left - v.left, y: b.top - v.top, w: b.width, h: b.height };
    }
    function shared(a, b) {
      var w = Math.min(a.x + a.w, b.x + b.w) - Math.max(a.x, b.x);
      var h = Math.min(a.y + a.h, b.y + b.h) - Math.max(a.y, b.y);
      return w > 0 && h > 0 ? w * h : 0;
    }
    // a number is no help where it hides another number or the thing it
    // numbers, so those cost more than anything else it covers
    function placeMarks() {
      var all = [].map.call(view.querySelectorAll('.text,.icon'), within), done = [];
      marks.forEach(function (mark, k) {
        var el = target(k), r = within(el), s = mark.offsetWidth, best = null, least = Infinity;
        var own = [].map.call(el.querySelectorAll('.text,.icon'), within);
        if (!own.length) own = [r];
        var left = r.x - 0.7 * s, right = r.x + r.w - 0.3 * s;
        var top = r.y - 0.7 * s, bottom = r.y + r.h - 0.3 * s, middle = r.y + (r.h - s) / 2;
        [[left, top], [right, top], [left, bottom], [right, bottom], [r.x - s, middle], [r.x + r.w, middle]].forEach(function (at) {
          var box = { x: Math.max(0, Math.min(at[0], view.offsetWidth - s)), y: Math.max(0, Math.min(at[1], view.offsetHeight - s)), w: s, h: s };
          var cost = 0;
          done.forEach(function (other) { if (shared(box, other)) cost += 1e9; });
          if (own.some(function (ink) { return shared(box, ink) > 0.25 * ink.w * ink.h; })) cost += 1e6;
          all.forEach(function (ink) { cost += shared(box, ink); });
          if (cost < least) { least = cost; best = box; }
        });
        done.push(best);
        mark.style.left = best.x + 'px';
        mark.style.top = best.y + 'px';
      });
    }
    // not scrollIntoView, which would scroll the page too
    function reveal(r) {
      var box = view.parentNode, room = Math.max(0, Math.min(2 * unit, (box.clientWidth - r.w) / 2)), to = box.scrollLeft;
      if (r.x + r.w + room > to + box.clientWidth) to = r.x + r.w + room - box.clientWidth;
      if (r.x - room < to) to = r.x - room;
      if (to !== box.scrollLeft) box.scrollTo({ left: to, behavior: calm ? 'auto' : 'smooth' });
    }
    function findNotes() {
      var at = heading(root);
      var list = [].filter.call(document.querySelectorAll('.ui-notes'), function (l) { return heading(l) === at; })[0];
      if (!list || tip) return;
      notes = [].map.call(list.querySelectorAll('ol > li'), function (li) { return li.innerHTML; }).slice(0, marks.length);
      tip = document.createElement('span');
      tip.className = 'tour-tip';
      root.insertBefore(tip, view.parentNode.nextSibling);
      var hint = document.createElement('span');
      hint.className = 'tour-hint';
      hint.textContent = 'Click a number to read it again.';
      root.querySelector('.hbar').appendChild(hint);
      root.classList.add('has-notes');
      // each part stays until its words are read
      var late = 0;
      tl.points.forEach(function (point, i) {
        write(i);
        var need = tl.read[0] + tl.read[1] * tip.textContent.trim().split(/\s+/).length;
        var more = notes[i] ? Math.max(0, need - (point[2] - point[1])) : 0;
        tl.moves[i][0] += late;
        tl.moves[i][1] += late;
        point[0] += late;
        point[1] += late;
        late += more;
        point[2] += late;
        tl.ends[i] += late;
      });
      tl.dur += late;
      root.tksHowto.dur = tl.dur;
      root.setAttribute('data-tl', JSON.stringify(tl));
    }
    function write(k) { tip.innerHTML = '<span class="ui-mark">' + (k + 1) + '</span>' + (notes[k] || ''); }
    // above its number and its part, under them where the window has no room
    // above; at the number alone where the part is so high that its edge is
    // far from it
    function showTip(k) {
      if (!tip) return;
      tip.classList.toggle('on', !!notes[k]);
      if (!notes[k]) return;
      write(k);
      tip.style.left = '0';
      var home = root.getBoundingClientRect(), mark = marks[k].getBoundingClientRect(), part = target(k).getBoundingClientRect();
      var tall = part.height > 3 * unit, gap = 0.3 * unit, bar = document.querySelector('header');
      var top = tall ? mark.top : Math.min(part.top, mark.top), low = tall ? mark.bottom : Math.max(part.bottom, mark.bottom);
      var y = top - gap - tip.offsetHeight, lowest = low + gap + tip.offsetHeight;
      if (y < (bar ? Math.max(0, bar.getBoundingClientRect().bottom) : 0) && lowest < window.innerHeight) y = low + gap;
      tip.style.left = Math.max(0, Math.min(mark.left - home.left, root.parentNode.clientWidth - tip.offsetWidth)) + 'px';
      tip.style.top = (y - home.top) + 'px';
    }
    function tourSeek(t) {
      var at = -1, going = -1, k, sight;
      placeMarks();
      tl.moves.forEach(function (mv, i) { if (t >= mv[0]) going = i; });
      tl.points.forEach(function (point, i) {
        marks[i].classList.toggle('on', t >= point[1]);
        if (inside(t, point[0], point[2])) at = i;
      });
      k = opened >= 0 ? opened : pointed ? pointed - 1 : at;
      showTip(opened >= 0 ? opened : pointed ? (onPicture ? pointed - 1 : -1) : at >= 0 && t >= tl.points[at][1] ? at : -1);
      frame.classList.toggle('on', k >= 0);
      if (k >= 0) {
        var r = within(target(k));
        frame.style.left = r.x + 'px';
        frame.style.top = r.y + 'px';
        frame.style.width = r.w + 'px';
        frame.style.height = r.h + 'px';
      }
      sight = pointed ? k : going;
      if (sight !== revealed) {
        revealed = sight;
        // a finished tour stays where the reader left it
        if (sight >= 0 && (pointed || t < tl.dur)) reveal(within(target(sight)));
      }
      movePointer(t);
      ptr.style.opacity = t > 0 && t < tl.dur ? '1' : '0';
      count(t);
    }

    // an open menu or a taller picture has its room from the start, so that
    // nothing on the page moves; on the box, so that the veil stays on the
    // picture. A sideways scrollbar takes its height out of the box
    function reserve() {
      var box = view.parentNode, top = origin().top, need = view.offsetHeight;
      frames.concat(menus).forEach(function (el) {
        need = Math.max(need, el.getBoundingClientRect().bottom - top);
      });
      box.style.minHeight = (Math.ceil(need) + box.offsetHeight - box.clientHeight) + 'px';
    }
    // a column thinner than the picture would leave the open menu, or what the
    // pointer goes to, out of sight; the end goes back to the left side, where
    // a tree has the names of its rows
    function follow(t) {
      var sight = -1, open = menus.filter(function (mn) { return mn.classList.contains('on'); });
      tl.moves.forEach(function (mv, k) { if (t >= mv[0]) sight = target(k); });
      if (open.length) sight = open[open.length - 1];
      if (t >= tl.dur) sight = view;
      if (sight === revealed) return;
      revealed = sight;
      if (sight !== -1) reveal(open.length && t < tl.dur ? together(open) : within(sight));
    }
    // the open menus as one rectangle; where the column is thinner than them
    // all, the stretch of it that keeps the newest whole and most of the rest
    function together(open) {
      var all = open.map(within), newest = all[all.length - 1];
      var left = Math.min.apply(null, all.map(function (r) { return r.x; }));
      var right = Math.max.apply(null, all.map(function (r) { return r.x + r.w; }));
      var wide = Math.min(right - left, view.parentNode.clientWidth);
      return { x: Math.min(Math.max(left, newest.x + newest.w - wide), newest.x), w: wide };
    }

    function seek(t) {
      var i, m, p, f = 0;
      last = t;
      if (tour) { tourSeek(t); return; }
      placeMenus();
      if (inPage) reserve();
      for (i = 0; i < tl.frames.length; i++) if (tl.frames[i][0] <= t) f = tl.frames[i][1];
      frames.forEach(function (fr, k) { fr.classList.toggle('on', k === tl.pic[f]); });
      fitCover(frames[tl.pic[f]]);
      if (tl.pic[f] !== announced) {
        announced = tl.pic[f];
        root.dispatchEvent(new CustomEvent('howto-picture', { detail: announced }));
      }
      menus.forEach(function (mn, k) {
        mn.classList.toggle('on', !!tl.menus[k] && inside(t, tl.menus[k][0], tl.menus[k][1]));
      });
      if (inPage) follow(t);
      lit.forEach(function (l) { l[0].classList.remove(l[1]); });
      lit = [];
      rows.forEach(function (r, k) { r.classList.toggle('is-active', firstActive[k]); });
      tl.row_steps.forEach(function (s) {
        if (t < tl.rings[s][0]) return;
        var row = target(s);
        [].forEach.call(row.parentNode.children, function (sib) {
          if (sib.classList.contains('el-list-row')) sib.classList.remove('is-active');
        });
        row.classList.add('is-active');
      });
      tl.hovers.forEach(function (h) {
        if (inside(t, h[0], h[1])) light(target(h[2]), 'is-hover');
      });
      tl.press.forEach(function (h) {
        if (inside(t, h[0], h[1])) light(target(h[2]), tl.item_steps.indexOf(h[2]) < 0 ? 'is-pressed' : 'is-hover');
      });
      movePointer(t);
      ring.style.opacity = '0';
      tl.rings.forEach(function (r, k) {
        p = (t - r[0]) / tl.ring;
        if (p < 0 || p > 1) return;
        var c = aim(k), e = edge(), most = Math.min(e[0] - c[0], e[1] - c[1]) / unit;
        ring.style.transform = 'translate(' + (c[0] - unit) + 'px,' + (c[1] - unit) + 'px) scale(' + Math.min(most, 0.15 + 0.85 * out(p)) + ')';
        ring.style.opacity = String(0.6 * (1 - p));
        ring.classList.toggle('right', tl.right[k] === 1);
      });
      // the keys held and the mouse button show from the pointer's arrival
      // until the press is over
      keys.style.opacity = '0';
      tl.chords.forEach(function (ch) {
        if (t < ch[0] || t >= ch[1]) return;
        var c = aim(ch[2]), e = edge(), y = c[1] + 0.9 * unit;
        keys.innerHTML = tl.chips[ch[2]];
        if (y + keys.offsetHeight > e[1]) y = Math.max(0, c[1] - 1.2 * unit);
        keys.style.transform = 'translate(' + Math.max(0, Math.min(c[0] + 0.5 * unit, e[0] - keys.offsetWidth)) + 'px,' + y + 'px)';
        keys.style.opacity = '1';
      });
      count(t);
    }
    function stop() { cancelAnimationFrame(raf); raf = 0; }
    function veil(on) {
      clearTimeout(late);
      root.classList.toggle('done', on);
      root.classList.remove('ready');
      if (on) late = setTimeout(function () { root.classList.add('ready'); }, tl.button_delay);
    }
    function play(from) {
      stop();
      veil(false);
      opened = -1;
      var t0 = performance.now() - (from || 0);
      resume = null;
      function tick(now) {
        var t = now - t0;
        if (t >= tl.dur) { raf = 0; seek(tl.dur); veil(true); return; }
        seek(t);
        raf = requestAnimationFrame(tick);
      }
      raf = requestAnimationFrame(tick);
    }
    function go(k) {
      stop();
      veil(false);
      opened = -1;
      k = Math.max(0, Math.min(tl.ends.length, k));
      resume = k === 0 ? 0 : tl.ends[k - 1];
      seek(resume);
    }
    // pause on picture j (0 is the start): the moment the step that brings it
    // in has ended, so its menu is shut and its row is lit
    function show(j) {
      var s = tl.pic.indexOf(j);
      go(s < 1 ? 0 : s);
    }
    [].forEach.call(root.querySelectorAll('.hb'), function (b) {
      b.addEventListener('click', function () {
        // a reader who steps first is not overtaken by the start in view
        touched = true;
        if (watch) watch.disconnect();
        var act = b.getAttribute('data-act');
        if (act === 'back') go(shown - 1);
        else if (act === 'next') go(shown + 1);
        else play(resume);
      });
    });
    if (again) again.addEventListener('click', function () { play(); });
    // a click on a number: every number is there, and this one says its words
    function open(k) {
      if (k === opened) return;
      touched = true;
      if (watch) watch.disconnect();
      stop();
      opened = k;
      seek(k < 0 ? last : tl.dur);
    }
    function point(n, picture) {
      pointed = n > marks.length ? 0 : n;
      onPicture = !!picture;
      if (!raf) seek(last);
    }
    root.tksHowto = { seek: seek, play: play, go: go, show: show, halt: stop, point: point, dur: tl.dur };
    marks.forEach(function (mark, k) {
      mark.addEventListener('click', function () { if (notes[k]) open(k === opened ? -1 : k); });
    });
    if (tour) {
      document.addEventListener('click', function (e) {
        if (opened >= 0 && !(e.target.closest && e.target.closest('.tour-mark,.tour-tip'))) open(-1);
      });
      document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && opened >= 0) open(-1); });
    }
    if (inPage) root.classList.add('is-live');
    // ?t=<ms> shows one moment and does not play, for a still of the page
    var still = /[?&]t=(\d+)/.exec(location.search);
    if (still) { seek(Number(still[1])); return; }
    if (inPage) { startInView(); return; }
    seek(0);
    if (hold) { return; }
    // not then(play): play would take what the promise gives as its start time
    (document.fonts && document.fonts.ready ? document.fonts.ready : Promise.resolve()).then(function () { play(); });

    // the end at once where nothing should move, or where the player cannot
    // tell when it is in view
    function startInView() {
      seek(0);
      if (window.ResizeObserver) {
        // a frame later: a size set inside the observer's own call is an error
        var resized = new ResizeObserver(function () {
          requestAnimationFrame(function () { if (!raf) seek(last); });
        });
        resized.observe(view);
        resized.observe(view.parentNode);
      }
      // the list of a tour stands after it, where the page may not have been
      // read yet
      var read = document.readyState !== 'loading' ? Promise.resolve() : new Promise(function (done) { document.addEventListener('DOMContentLoaded', done); });
      Promise.all([document.fonts && document.fonts.ready, read]).then(function () {
        if (tour) { findNotes(); if (!raf) seek(last); }
        if (touched) return;
        if (calm || !window.IntersectionObserver) { seek(tl.dur); veil(true); return; }
        seek(0);
        watch = new IntersectionObserver(function (entries) {
          if (!entries.some(function (e) { return e.intersectionRatio >= 0.4; })) return;
          watch.disconnect();
          play();
        }, { threshold: 0.4 });
        watch.observe(root);
      });
    }
  }

  // the heading an element stands under, or null
  function heading(el) {
    var found = null;
    [].forEach.call(document.querySelectorAll('h1,h2,h3,h4,h5,h6'), function (h) {
      if (h.compareDocumentPosition(el) & Node.DOCUMENT_POSITION_FOLLOWING) found = h;
    });
    return found;
  }

  // on the document, so that a copy of the text (the wiki's section pop-up)
  // frames its part too. A number belongs to the tour under the same heading
  function link(e, on) {
    var mark = e.target.closest && e.target.closest('[data-ui-mark]');
    if (!mark) return;
    var at = heading(mark);
    var tour = [].filter.call(document.querySelectorAll('.howto.is-tour'), function (t) { return heading(t) === at; })[0];
    if (tour && tour.tksHowto) tour.tksHowto.point(on ? Number(mark.getAttribute('data-ui-mark')) : 0, mark.classList.contains('tour-mark'));
  }
  if (!window.tksHowto) {
    [['mouseover', true], ['mouseout', false], ['focusin', true], ['focusout', false]].forEach(function (pair) {
      document.addEventListener(pair[0], function (e) { link(e, pair[1]); });
    });
  }

  // a player marked data-lazy is started by the page that moves it into
  // view, once it has a size to measure; init(root, true) shows the first
  // picture and waits for the page to play or pause it
  window.tksHowto = { init: init };
  function initAll() {
    [].forEach.call(document.querySelectorAll('.howto[data-tl]:not([data-lazy])'), init);
  }
  initAll();
  // a page may load this right after its first player, before it has read the
  // ones further down
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', initAll);
})();
