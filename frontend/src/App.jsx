import { useEffect, useState } from "react";

function App() {
  const [clusters, setClusters] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    fetch("http://localhost:8000/api/v1/clusters")
      .then((response) => {
        if (!response.ok) {
          throw new Error("Failed to fetch clusters");
        }
        return response.json();
      })
      .then((data) => setClusters(data))
      .catch(() => setError("Unable to connect to the backend"))
      .finally(() => setLoading(false));
  }, []);

  return (
    <main className="min-h-screen bg-slate-950 p-8 text-slate-100">
      <div className="mx-auto max-w-6xl">
        <h1 className="text-3xl font-bold">Kubernetes Operations Platform</h1>

        <p className="mt-2 text-slate-400">Multi-Cluster Inventory</p>

        <section className="mt-8 rounded-lg border border-slate-800 bg-slate-900 p-6">
          <h2 className="text-xl font-semibold">Registered Clusters</h2>

          {loading && <p className="mt-4">Loading clusters...</p>}

          {error && <p className="mt-4 text-red-400">{error}</p>}

          {!loading && !error && clusters.length === 0 && (
            <p className="mt-4 text-slate-400">No clusters registered.</p>
          )}

          {!loading && !error && clusters.length > 0 && (
            <div className="mt-4 overflow-x-auto">
              <table className="w-full text-left">
                <thead className="border-b border-slate-700 text-slate-400">
                  <tr>
                    <th className="p-3">Name</th>
                    <th className="p-3">Environment</th>
                    <th className="p-3">Provider</th>
                    <th className="p-3">Status</th>
                    <th className="p-3">Region</th>
                  </tr>
                </thead>

                <tbody>
                  {clusters.map((cluster) => (
                    <tr key={cluster.id} className="border-b border-slate-800">
                      <td className="p-3">{cluster.name}</td>
                      <td className="p-3">{cluster.environment}</td>
                      <td className="p-3">{cluster.provider}</td>
                      <td className="p-3">{cluster.status}</td>
                      <td className="p-3">{cluster.region ?? "-"}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </section>
      </div>
    </main>
  );
}

export default App;
