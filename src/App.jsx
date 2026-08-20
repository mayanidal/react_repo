import { useState } from "react";
import Header from "./components/Header";
import CourseList from "./components/CourseList";
import "./App.css";

const courses = [
  {
    id: 1,
    name: "Artificial Intelligence",
    instructor: "Dr. Ahmad",
    status: "Active",
  },
  {
    id: 2,
    name: "Machine Learning",
    instructor: "Dr. Sara",
    status: "Active",
  },
  {
    id: 3,
    name: "Web Development",
    instructor: "Dr. Omar",
    status: "Completed",
  },
  {
    id: 4,
    name: "Database Systems",
    instructor: "Dr. Lina",
    status: "Active",
  },
];

function App() {
  const [filter, setFilter] = useState("All");

  const filteredCourses =
    filter === "All"
      ? courses
      : courses.filter((course) => course.status === filter);

  return (
    <div className="container">
      <Header />

      <div className="filter-section">
        <label htmlFor="filter">Filter courses: </label>

        <select
          id="filter"
          value={filter}
          onChange={(event) => setFilter(event.target.value)}
        >
          <option value="All">All</option>
          <option value="Active">Active</option>
          <option value="Completed">Completed</option>
        </select>
      </div>

      <CourseList courses={filteredCourses} />
    </div>
  );
}

export default App;