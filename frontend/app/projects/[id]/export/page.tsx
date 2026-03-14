'use client';

import { useParams } from 'next/navigation';
import { useState } from 'react';
import { Button } from '@/components/ui/button';
import { Card } from '@/components/ui/card';
import { api } from '@/lib/api';

export default function ExportPage() {
  const { id } = useParams<{ id: string }>();
  const [message, setMessage] = useState('');

  const exportDoc = async (format: 'docx' | 'pdf') => {
    const { data } = await api.post('/document/export', { project_id: Number(id), format });
    setMessage(`导出成功: ${data.object_key}`);
  };

  return (
    <div className="mx-auto max-w-2xl">
      <Card>
        <h2 className="mb-4 text-xl font-semibold">文档导出</h2>
        <div className="flex gap-3">
          <Button onClick={() => exportDoc('docx')}>导出 DOCX</Button>
          <Button variant="outline" onClick={() => exportDoc('pdf')}>导出 PDF</Button>
        </div>
        {message && <p className="mt-4 rounded-md bg-muted p-3 text-sm">{message}</p>}
      </Card>
    </div>
  );
}
