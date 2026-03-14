'use client';

import { useState } from 'react';
import { useParams, useRouter } from 'next/navigation';
import { Button } from '@/components/ui/button';
import { Card } from '@/components/ui/card';
import { api } from '@/lib/api';

export default function ParsePage() {
  const { id } = useParams<{ id: string }>();
  const router = useRouter();
  const [file, setFile] = useState<File | null>(null);
  const [provider, setProvider] = useState('openai');
  const [model, setModel] = useState('gpt-4o-mini');
  const [result, setResult] = useState('');

  const onParse = async () => {
    if (!file) return;
    const form = new FormData();
    form.append('project_id', id);
    form.append('provider', provider);
    form.append('model', model);
    form.append('file', file);
    const { data } = await api.post('/tender/parse', form);
    setResult(JSON.stringify(data.parsed_result, null, 2));
  };

  return (
    <div className="space-y-4">
      <Card>
        <h2 className="mb-3 text-xl font-semibold">招标文件解析</h2>
        <div className="flex flex-wrap gap-3">
          <input type="file" onChange={(e) => setFile(e.target.files?.[0] || null)} />
          <select className="rounded-md border px-3" value={provider} onChange={(e) => setProvider(e.target.value)}>
            <option value="openai">OpenAI</option>
            <option value="claude">Claude</option>
            <option value="deepseek">DeepSeek</option>
            <option value="ollama">Ollama(本地)</option>
          </select>
          <input className="rounded-md border px-3" value={model} onChange={(e) => setModel(e.target.value)} />
          <Button onClick={onParse}>开始解析</Button>
          <Button variant="outline" onClick={() => router.push(`/projects/${id}/outline`)}>下一步：生成目录</Button>
        </div>
      </Card>
      {result && (
        <Card>
          <pre className="overflow-auto text-xs">{result}</pre>
        </Card>
      )}
    </div>
  );
}
