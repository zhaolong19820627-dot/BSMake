import './globals.css';
import type { Metadata } from 'next';
import { ReactNode } from 'react';
import { QueryProvider } from '@/lib/query-client';
import { AppShell } from '@/components/app-shell';

export const metadata: Metadata = {
  title: 'AI Bid Document Generator',
  description: 'SaaS platform for automated bid document generation'
};

export default function RootLayout({ children }: Readonly<{ children: ReactNode }>) {
  return (
    <html lang="zh-CN">
      <body>
        <QueryProvider>
          <AppShell>{children}</AppShell>
        </QueryProvider>
      </body>
    </html>
  );
}
