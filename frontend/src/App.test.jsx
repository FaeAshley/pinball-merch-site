import { render, screen } from "@testing-library/react";
import App from "./App";
import { describe, it } from "vitest";

describe("App component", () => {
  it("renders headline", () => {
    render(<App />);
    // if this text isn't found, getByText will throw and the test will fail
    screen.getByText(/Flask says/i);
  });
});
