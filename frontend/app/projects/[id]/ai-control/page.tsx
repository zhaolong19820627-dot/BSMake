'use client';

import { useParams, useRouter } from 'next/navigation';
import { useState } from 'react';
import { Button } from '@/components/ui/button';
import { Card } from '@/components/ui/card';
import { Input } from '@/components/ui/input';
import { api } from '@/lib/api';

export default function AiControlPage() {
  const { id } = useParams<{ id: string }>();
  const router = useRouter();
  const [provider, setProvider] = useState('ollama');
  const [model, setModel] = useState('qwen2.5:14b');

  const generateAll = async () => {
    await api.post('/section/generate_all', { project_id: Number(id), provider, model });
    router.push(`/projects/${id}/sections`);
  };

  return (
    <div className="mx-auto max-w-2xl">
      <Card>
        <h2 className="mb-4 text-xl font-semibold">AI生成控制台</h2>
        <div className="grid gap-3">
          <label className="text-sm">模型供应商</label>
          <select className="h-10 rounded-md border px-3" value={provider} onChange={(e) => setProvider(e.target.value)}>
            <option value="openai">OpenAI</option>
            <option value="claude">Claude</option>
            <option value="deepseek">DeepSeek</option>
            <option value="ollama">Ollama（本地部署）</option>
          </select>
          <label className="text-sm">模型名称</label>
          <Input value={model} onChange={(e) => setModel(e.target.value)} placeholder="例如 gpt-4o-mini / claude-3-5-sonnet / deepseek-chat" />
          <Button onClick={generateAll}>按目录自动生成全部章节</Button>
          <Button variant="outline" onClick={() => router.push(`/projects/${id}/risk`)}>下一步：风险检测</Button>
        </div>
      </Card>
    </div>
  );
}
