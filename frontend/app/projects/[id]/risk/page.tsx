'use client';

import { useParams, useRouter } from 'next/navigation';
import { useState } from 'react';
import { Button } from '@/components/ui/button';
import { Card } from '@/components/ui/card';
import { api } from '@/lib/api';

type Report = {
  coverage_score: number;
  missing_items: string[];
  compliance_risks: string[];
  suggestions: string[];
};

export default function RiskPage() {
  const { id } = useParams<{ id: string }>();
  const router = useRouter();
  const [report, setReport] = useState<Report | null>(null);

  const runRisk = async () => {
    const { data } = await api.get(`/risk/analyze/${id}`);
    setReport(data);
  };

  return (
    <div className="space-y-4">
      <Card className="flex items-center justify-between">
        <h2 className="text-xl font-semibold">风险报告</h2>
        <div className="flex gap-2">
          <Button onClick={runRisk}>执行风险检测</Button>
          <Button variant="outline" onClick={() => router.push(`/projects/${id}/export`)}>下一步：导出文档</Button>
        </div>
      </Card>
      {report && (
        <Card>
          <p className="text-3xl font-semibold">覆盖评分：{report.coverage_score}</p>
          <div className="mt-4 grid gap-3 text-sm">
            <p>缺失项：{report.missing_items.join('；')}</p>
            <p>合规风险：{report.compliance_risks.join('；')}</p>
            <p>改进建议：{report.suggestions.join('；')}</p>
          </div>
        </Card>
      )}
    </div>
  );
}
