'use client';

import { useEffect, useState } from 'react';
import { useParams, useRouter } from 'next/navigation';
import { Button } from '@/components/ui/button';
import { Card } from '@/components/ui/card';
import { api } from '@/lib/api';

type Item = { title: string; order_no: number; description?: string };

export default function OutlinePage() {
  const { id } = useParams<{ id: string }>();
  const router = useRouter();
  const [items, setItems] = useState<Item[]>([]);

  const load = async () => {
    const { data } = await api.get(`/outline/${id}`);
    setItems(data);
  };

  useEffect(() => {
    load();
  }, []);

  const onGenerate = async () => {
    await api.post('/outline/generate', { project_id: Number(id), provider: 'openai', model: 'gpt-4o-mini' });
    await load();
  };

  const move = (index: number, dir: -1 | 1) => {
    const target = index + dir;
    if (target < 0 || target >= items.length) return;
    const copy = [...items];
    [copy[index], copy[target]] = [copy[target], copy[index]];
    setItems(copy.map((it, idx) => ({ ...it, order_no: idx + 1 })));
  };

  const onSave = async () => {
    await api.post('/outline/reorder', { project_id: Number(id), items });
  };

  return (
    <div className="space-y-4">
      <Card className="flex items-center justify-between">
        <h2 className="text-xl font-semibold">标书目录生成</h2>
        <div className="flex gap-2">
          <Button onClick={onGenerate}>AI生成目录</Button>
          <Button variant="outline" onClick={onSave}>保存顺序</Button>
          <Button variant="outline" onClick={() => router.push(`/projects/${id}/sections`)}>下一步：章节编写</Button>
        </div>
      </Card>
      {items.map((item, idx) => (
        <Card key={`${item.title}-${idx}`} className="flex items-center justify-between">
          <div>
            <p className="font-medium">{item.order_no}. {item.title}</p>
            <p className="text-sm text-gray-500">{item.description}</p>
          </div>
          <div className="flex gap-2">
            <Button size="sm" variant="outline" onClick={() => move(idx, -1)}>上移</Button>
            <Button size="sm" variant="outline" onClick={() => move(idx, 1)}>下移</Button>
          </div>
        </Card>
      ))}
    </div>
  );
}
