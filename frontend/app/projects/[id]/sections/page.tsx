'use client';

import { useEffect, useState } from 'react';
import { useParams, useRouter } from 'next/navigation';
import { Button } from '@/components/ui/button';
import { Card } from '@/components/ui/card';
import { Textarea } from '@/components/ui/textarea';
import { api } from '@/lib/api';

type Section = { id: number; title: string; content: string; version: number };

export default function SectionsPage() {
  const { id } = useParams<{ id: string }>();
  const router = useRouter();
  const [sections, setSections] = useState<Section[]>([]);

  const load = async () => {
    const { data } = await api.get(`/section/${id}`);
    setSections(data);
  };

  useEffect(() => {
    load();
  }, []);

  const save = async (sectionId: number, content: string) => {
    await api.put(`/section/${sectionId}`, { content });
    await load();
  };

  return (
    <div className="space-y-4">
      <Card className="flex items-center justify-between">
        <h2 className="text-xl font-semibold">章节编辑器</h2>
        <Button variant="outline" onClick={() => router.push(`/projects/${id}/ai-control`)}>AI生成控制</Button>
      </Card>
      {sections.map((s) => (
        <SectionCard key={s.id} section={s} onSave={save} />
      ))}
    </div>
  );
}

function SectionCard({ section, onSave }: { section: Section; onSave: (id: number, content: string) => Promise<void> }) {
  const [content, setContent] = useState(section.content);
  return (
    <Card>
      <div className="mb-2 flex items-center justify-between">
        <h3 className="font-semibold">{section.title}</h3>
        <span className="text-xs text-gray-500">v{section.version}</span>
      </div>
      <Textarea className="min-h-52" value={content} onChange={(e) => setContent(e.target.value)} />
      <div className="mt-3">
        <Button onClick={() => onSave(section.id, content)}>保存版本</Button>
      </div>
    </Card>
  );
}
