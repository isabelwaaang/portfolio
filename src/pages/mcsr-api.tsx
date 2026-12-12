import { useEffect, useState } from "react";

export default function ImageApi() {
  const [data, setData] = useState<unknown>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    fetch("/api/mcsr/p1cotee")
      .then((res) => {
        if (!res.ok) throw new Error("Request failed");
        return res.json();
      })
      .then(setData)
      .catch((e) => setError(e.message));
  }, []);

  if (error) return <p>{error}</p>;
  return <pre>{JSON.stringify(data, null, 2)}</pre>;
}