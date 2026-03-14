'use client';

import Link from 'next/link';
import { usePathname } from 'next/navigation';
import { ReactNode } from 'react';

const nav = [
  { href: '/projects', label: '项目列表' },
  { href: '/projects/new', label: '新建项目' }
];

export function AppShell({ children }: { children: ReactNode }) {
  const pathname = usePathname();
  return (
    <div className="mx-auto flex min-h-screen w-full max-w-7xl gap-4 p-4 md:p-6">
      <aside className="hidden w-60 rounded-xl border border-border bg-white/80 p-4 md:block">
        <h1 className="text-lg font-semibold">AI 标书自动编制</h1>
        <p className="mt-1 text-xs text-gray-500">SaaS Bid Platform</p>
        <nav className="mt-6 space-y-1">
          {nav.map((item) => (
            <Link
              key={item.href}
              className={`block rounded-md px-3 py-2 text-sm ${pathname.startsWith(item.href) ? 'bg-muted font-medium' : 'hover:bg-muted'}`}
              href={item.href}
            >
              {item.label}
            </Link>
          ))}
        </nav>
      </aside>
      <main className="flex-1">{children}</main>
    </div>
  );
}
