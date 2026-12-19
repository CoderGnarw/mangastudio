import {describe,it,expect} from 'vitest';
import {splitStoryBeats,orderedPanels,validateProjectPackage} from './core.js';

describe('story and page helpers',()=>{
  it('handles empty stories and keeps line boundaries intact',()=>{
    expect(splitStoryBeats('')).toEqual([]);
    expect(splitStoryBeats('  Hana waits.\n\nRen arrives.  ')).toEqual(['Hana waits.','Ren arrives.']);
    expect(splitStoryBeats('User-authored dialogue stays as written.')).toEqual(['User-authored dialogue stays as written.']);
  });
  it('orders panels for the selected reading direction',()=>{
    const panels=[{id:1},{id:2},{id:3}];
    expect(orderedPanels(panels,'ltr').map(x=>x.id)).toEqual([1,2,3]);
    expect(orderedPanels(panels,'rtl').map(x=>x.id)).toEqual([3,2,1]);
    expect(panels.map(x=>x.id)).toEqual([1,2,3]);
  });
  it('rejects malformed packages and preserves editable text',()=>{
    const pkg={format:'inkframe-project',pages:[{panels:[{text:'A source line.'}]}]};
    expect(validateProjectPackage(pkg).pages[0].panels[0].text).toBe('A source line.');
    expect(()=>validateProjectPackage({})).toThrow('Invalid Inkframe project package');
    expect(()=>validateProjectPackage({format:'inkframe-project',pages:[{panels:[{}]}]})).toThrow('Panel text must be a string');
  });
});
