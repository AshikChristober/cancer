export default function ResultCard({ result }) {
  return (
    <div className="bg-green-50 border border-green-300 rounded-lg p-6 text-center">
      <h2 className="text-xl font-semibold text-green-800">
        Prediction Result
      </h2>

      <p className="mt-2 text-lg text-gray-800">
        <span className="font-bold">Class:</span> {result.predicted_class}
      </p>

      <p className="mt-1 text-lg text-gray-800">
        <span className="font-bold">Confidence:</span> {result.confidence}%
      </p>
    </div>
  );
}
