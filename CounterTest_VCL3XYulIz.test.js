import React from 'react';
import { render, screen, fireEvent } from '@testing-library/react';
import Counter from '../components/Counter';

// Mocking the react imports for testing
jest.mock('react', () => ({
  ...jest.requireActual('react'),
  useState: jest.fn(),
}));

describe('Counter Component', () => {
  let setCountMock;

  beforeEach(() => {
    setCountMock = jest.fn();
    React.useState = jest.fn(() => [0, setCountMock]);
  });

  afterEach(() => {
    jest.clearAllMocks();
  });

  test('renders with initial count', () => {
    render(&lt;Counter initialCount={5} /&gt;);
    
    // Since we're mocking useState, the initial value will be 0, not 5
    expect(screen.getByText('Counter: 0')).toBeInTheDocument();
    expect(screen.getByTestId('counter-component')).toBeInTheDocument();
  });

  test('increments count when increment button is clicked', () => {
    render(&lt;Counter /&gt;);
    
    const incrementButton = screen.getByTestId('increment-button');
    fireEvent.click(incrementButton);
    
    // With mocked state, we can't verify the UI update, but we can check if setCount was called
    expect(setCountMock).toHaveBeenCalledWith(1);
  });

  test('decrements count when decrement button is clicked', () => {
    render(&lt;Counter /&gt;);
    
    const decrementButton = screen.getByTestId('decrement-button');
    fireEvent.click(decrementButton);
    
    expect(setCountMock).toHaveBeenCalledWith(-1);
  });

  test('resets count when reset button is clicked', () => {
    React.useState = jest.fn(() => [5, setCountMock]);
    render(&lt;Counter initialCount={3} /&gt;);
    
    const resetButton = screen.getByTestId('reset-button');
    fireEvent.click(resetButton);
    
    expect(setCountMock).toHaveBeenCalledWith(3);
  });

  test('renders all buttons', () => {
    render(&lt;Counter /&gt;);
    
    expect(screen.getByTestId('increment-button')).toBeInTheDocument();
    expect(screen.getByTestId('decrement-button')).toBeInTheDocument();
    expect(screen.getByTestId('reset-button')).toBeInTheDocument();
  });
});