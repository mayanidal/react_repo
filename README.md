# React + Vite

This template provides a minimal setup to get React working in Vite with HMR and some ESLint rules.

Currently, two official plugins are available:

- [@vitejs/plugin-react](https://github.com/vitejs/vite-plugin-react/blob/main/packages/plugin-react) uses [Oxc](https://oxc.rs)
- [@vitejs/plugin-react-swc](https://github.com/vitejs/vite-plugin-react/blob/main/packages/plugin-react-swc) uses [SWC](https://swc.rs/)

## React Compiler

The React Compiler is not enabled on this template because of its impact on dev & build performances. To add it, see [this documentation](https://react.dev/learn/react-compiler/installation).

## Expanding the ESLint configuration

If you are developing a production application, we recommend using TypeScript with type-aware lint rules enabled. Check out the [TS template](https://github.com/vitejs/vite/tree/main/packages/create-vite/template-react-ts) for information on how to integrate TypeScript and [`typescript-eslint`](https://typescript-eslint.io) in your project.



# Course Dashboard

A simple and responsive Course Dashboard built with React and Vite.

The application displays a list of university courses and allows the user to filter courses based on their status, such as Active or Completed.

## Project Idea

I created this project to practice the main React concepts learned in the course, including:

- Components

- JSX

- Props

- State

- Events

- Dynamic rendering

- Array `.map()`

- CSS

- Responsive design

## Features

- Display multiple courses dynamically.

- Show course name, instructor, and status.

- Filter courses by status.

- Use React state with `useState()`.

- Use props to pass data between components.

- Use `.map()` to render course cards.

- Responsive layout for desktop, tablet, and mobile screens.

- Clean and organized component structure.

## Technologies Used

- React

- Vite

- JavaScript

- HTML

- CSS

## Project Structure

```text

react_repo/

│

├── src/

│   ├── components/

│   │   ├── Header.jsx

│   │   ├── CourseCard.jsx

│   │   └── CourseList.jsx

│   │

│   ├── App.jsx

│   ├── App.css

│   ├── index.css

│   └── main.jsx

│

├── public/

├── index.html

├── package.json

└── vite.config.js
 
