import useSWR from 'swr';
const fetcher = (...args) => fetch(...args).then(r=>r.json());

export default function Users() {
  const { data } = useSWR('/api/users', fetcher);
  return (
    <div style={{ padding: 20 }}>
      <h2>Users</h2>
      <pre>{JSON.stringify(data || {msg: 'No backend proxy configured'}, null, 2)}</pre>
    </div>
  )
}
