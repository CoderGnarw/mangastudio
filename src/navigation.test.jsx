// @vitest-environment jsdom
import React from 'react';
import {afterEach,describe,it,expect} from 'vitest';
import {cleanup,fireEvent,render,screen} from '@testing-library/react';
import {App} from './main.jsx';

afterEach(()=>{cleanup();localStorage.clear()});

describe('workspace navigation',()=>{
  it('opens distinct storyboard, references, and export workspaces',()=>{
    render(<App/>);
    fireEvent.click(screen.getByRole('button',{name:'Storyboard'}));
    expect(screen.getByText('Review the scene rhythm and panel sequence before drafting page art.')).toBeTruthy();
    expect(screen.getByText('A quiet beginning')).toBeTruthy();

    fireEvent.click(screen.getByRole('button',{name:'References'}));
    expect(screen.getByText('Choose which locally selected images inform your pages. Nothing is uploaded in this demo.')).toBeTruthy();
    expect(screen.getByText('References stay on your device')).toBeTruthy();

    fireEvent.click(screen.getByRole('button',{name:'Export & checks'}));
    expect(screen.getByText('Review the project package before downloading it.')).toBeTruthy();
    expect(screen.getByRole('button',{name:'Download project package'})).toBeTruthy();
  });

  it('shows the editable script and returns to the page editor',()=>{
    render(<App/>);
    fireEvent.click(screen.getAllByRole('button',{name:'Story & script'})[0]);
    expect(screen.getByRole('textbox',{name:'Story script'})).toBeTruthy();
    fireEvent.click(screen.getByRole('button',{name:'Page editor'}));
    expect(screen.getByText('PAGE')).toBeTruthy();
    expect(screen.getByText('Panel details')).toBeTruthy();
  });
});
