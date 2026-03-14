'use client';

import { useState } from 'react';
import { useRouter } from 'next/navigation';
import { Button } from '@/components/ui/button';
import { Card } from '@/components/ui/card';
import { Input } from '@/components/ui/input';
import { api } from '@/lib/api';
import { useAuth } from '@/hooks/use-auth';

export default function LoginPage() {
  const router = useRouter();
  const { saveToken } = useAuth();
  const [email, setEmail] = useState('admin@example.com');
  const [password, setPassword] = useState('123456');

  const onLogin = async () => {
    const { data } = await api.post('/auth/login', { email, password });
    saveToken(data.access_token);
    router.push('/projects');
  };

  return (
    <div className="mx-auto max-w-md pt-16">
      <Card>
        <h2 className="mb-4 text-2xl font-semibold">登录</h2>
        <div className="space-y-3">
          <Input value={email} onChange={(e) => setEmail(e.target.value)} placeholder="邮箱" />
          <Input value={password} onChange={(e) => setPassword(e.target.value)} placeholder="密码" type="password" />
          <Button className="w-full" onClick={onLogin}>登录系统</Button>
        </div>
      </Card>
    </div>
  );
}
