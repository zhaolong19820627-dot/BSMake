'use client';

import Link from 'next/link';
import { useQuery } from '@tanstack/react-query';
import { Card } from '@/components/ui/card';
import { api } from '@/lib/api';

type Project = {
  id: number;
  project_name: string;
  tender_company: string;
  status: string;
};

export default function ProjectsPage() {
  const { data } = useQuery({
    queryKey: ['projects'],
    queryFn: async () => (await api.get<Project[]>('/project/list')).data
  });

  return (
    <div className="space-y-4">
      <div className="flex items-center justify-between">
        <h2 className="text-2xl font-semibold">项目列表</h2>
        <Link className="rounded-md bg-primary px-3 py-2 text-sm text-white" href="/projects/new">新建项目</Link>
      </div>
      <div className="grid gap-3">
        {(data || []).map((item) => (
          <Card key={item.id} className="flex items-center justify-between">
            <div>
              <p className="font-medium">{item.project_name}</p>
              <p className="text-sm text-gray-500">{item.tender_company} · {item.status}</p>
            </div>
            <div className="flex gap-2 text-sm">
              <Link href={`/projects/${item.id}/parse`}>解析</Link>
              <Link href={`/projects/${item.id}/outline`}>目录</Link>
              <Link href={`/projects/${item.id}/sections`}>章节</Link>
              <Link href={`/projects/${item.id}/risk`}>风险</Link>
              <Link href={`/projects/${item.id}/export`}>导出</Link>
            </div>
          </Card>
        ))}
      </div>
    </div>
  );
}
