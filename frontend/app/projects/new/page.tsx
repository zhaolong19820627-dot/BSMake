'use client';

import { useState } from 'react';
import { useRouter } from 'next/navigation';
import { Button } from '@/components/ui/button';
import { Card } from '@/components/ui/card';
import { Input } from '@/components/ui/input';
import { api } from '@/lib/api';

export default function NewProjectPage() {
  const router = useRouter();
  const [form, setForm] = useState({
    project_name: '',
    tender_company: '',
    project_type: '',
    budget: ''
  });

  const onCreate = async () => {
    const { data } = await api.post('/project/create', {
      ...form,
      budget: form.budget ? Number(form.budget) : null
    });
    router.push(`/projects/${data.id}/parse`);
  };

  return (
    <div className="mx-auto max-w-2xl">
      <Card>
        <h2 className="mb-4 text-xl font-semibold">新建标书项目</h2>
        <div className="grid gap-3">
          <Input placeholder="项目名称" value={form.project_name} onChange={(e) => setForm({ ...form, project_name: e.target.value })} />
          <Input placeholder="招标单位" value={form.tender_company} onChange={(e) => setForm({ ...form, tender_company: e.target.value })} />
          <Input placeholder="项目类型" value={form.project_type} onChange={(e) => setForm({ ...form, project_type: e.target.value })} />
          <Input placeholder="预算" value={form.budget} onChange={(e) => setForm({ ...form, budget: e.target.value })} />
          <Button onClick={onCreate}>创建并进入解析</Button>
        </div>
      </Card>
    </div>
  );
}
