import { JSX } from "react";
import { Link, useLocation } from "react-router-dom";

export default function NotFound(): JSX.Element {
    const location = useLocation();
    return (
    <div className="bg-white shadow-lg rounded-lg max-w-3xl mx-auto p-8">
      <h2 className="text-5xl font-extrabold text-center text-gray-900 mb-4">
        Page not found
      </h2>
      <p className="text-xl text-gray-700 text-center mb-8">
        Oops, the page for <code>{location.pathname}</code> does not exist (yet).
      </p>

      <div className="text-center mt-8">
        <Link to="/" className="inline-block bg-blue-600 text-white px-6 py-3 rounded-md hover:bg-blue-700 transition">Back to Home</Link>
      </div>
    </div>
    );
}
