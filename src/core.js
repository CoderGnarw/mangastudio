export function splitStoryBeats(text) {
  return String(text ?? '').split(/\n+/).map(line => line.trim()).filter(Boolean);
}

export function orderedPanels(panels, direction = 'rtl') {
  const copy = [...panels];
  return direction === 'ltr' ? copy : copy.reverse();
}

export function validateProjectPackage(input) {
  if (!input || input.format !== 'inkframe-project' || !Array.isArray(input.pages)) {
    throw new TypeError('Invalid Inkframe project package');
  }
  for (const page of input.pages) {
    if (!Array.isArray(page.panels)) throw new TypeError('Invalid page panels');
    for (const panel of page.panels) {
      if (typeof panel.text !== 'string') throw new TypeError('Panel text must be a string');
    }
  }
  return input;
}
