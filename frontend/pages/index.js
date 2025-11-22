import Link from 'next/link';

export default function Home() {
  return (
    <div style={{ padding: 24 }}>
      <h1>Unified AI Command Centre — Admin</h1>
      <ul>
        <li><Link href="/users">Users</Link></li>
        <li><Link href="/conversations">Conversations</Link></li>
        <li><Link href="/workflows">Workflows</Link></li>
      </ul>
    </div>
  )
}
