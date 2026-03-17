import { useState } from "react";
import UploadCard from "./components/UploadCard";
import ResultCard from "./components/ResultCard";

export default function App() {
  const [result, setResult] = useState(null);

  return (
    <div className="min-h-screen flex items-center justify-center p-6">
      <div className="max-w-xl w-full space-y-6">
        <h1 className="text-3xl font-bold text-center text-gray-800">
          Lung & Colon Cancer Detection
        </h1>

        <UploadCard setResult={setResult} />

        {result && <ResultCard result={result} />}
      </div>
    </div>
  );
}
