import React, { useState, useEffect } from 'react';
import axios from 'axios';
import './Dashboard.css';

interface DashboardData {
  total_companies: number;
  total_subsidies: number;
  avg_subsidy_per_company: number;
  avg_success_probability: number;
  classification_distribution: Record<string, number>;
  regional_distribution: Record<string, number>;
  industry_distribution: Record<string, number>;
  total_challenges: number;
  ai_solvable_challenges: number;
  challenges_by_perspective: Record<string, number>;
}

const Dashboard: React.FC = () => {
  const [data, setData] = useState<DashboardData | null>(null);
  const [loading, setLoading] = useState(true);
  const [activeTab, setActiveTab] = useState('overview');

  useEffect(() => {
    fetchDashboardData();
  }, []);

  const fetchDashboardData = async () => {
    try {
      const response = await axios.get(
        `${process.env.REACT_APP_API_URL}/dashboard/summary`
      );
      setData(response.data);
      setLoading(false);
    } catch (error) {
      console.error('ダッシュボードデータの取得に失敗しました:', error);
      setLoading(false);
    }
  };

  if (loading) {
    return <div className="dashboard-loading">読み込み中...</div>;
  }

  if (!data) {
    return <div className="dashboard-error">データの取得に失敗しました</div>;
  }

  return (
    <div className="dashboard-container">
      <header className="dashboard-header">
        <h1>事業再構築補助金 分析ダッシュボード</h1>
        <p>勝てる事業パターンの構造分析</p>
      </header>

      <nav className="dashboard-tabs">
        <button
          className={`tab ${activeTab === 'overview' ? 'active' : ''}`}
          onClick={() => setActiveTab('overview')}
        >
          概要
        </button>
        <button
          className={`tab ${activeTab === 'classification' ? 'active' : ''}`}
          onClick={() => setActiveTab('classification')}
        >
          分類別分析
        </button>
        <button
          className={`tab ${activeTab === 'regional' ? 'active' : ''}`}
          onClick={() => setActiveTab('regional')}
        >
          地域別分析
        </button>
        <button
          className={`tab ${activeTab === 'industry' ? 'active' : ''}`}
          onClick={() => setActiveTab('industry')}
        >
          産業別分析
        </button>
        <button
          className={`tab ${activeTab === 'challenges' ? 'active' : ''}`}
          onClick={() => setActiveTab('challenges')}
        >
          課題ランキング
        </button>
      </nav>

      <main className="dashboard-content">
        {activeTab === 'overview' && (
          <OverviewSection data={data} />
        )}
        {activeTab === 'classification' && (
          <ClassificationSection data={data} />
        )}
        {activeTab === 'regional' && (
          <RegionalSection />
        )}
        {activeTab === 'industry' && (
          <IndustrySection />
        )}
        {activeTab === 'challenges' && (
          <ChallengesSection data={data} />
        )}
      </main>
    </div>
  );
};

const OverviewSection: React.FC<{ data: DashboardData }> = ({ data }) => {
  const formatNumber = (num: number) => {
    return new Intl.NumberFormat('ja-JP').format(Math.round(num));
  };

  return (
    <div className="section overview-section">
      <h2>概要</h2>
      <div className="metrics-grid">
        <div className="metric-card">
          <div className="metric-label">対象企業数</div>
          <div className="metric-value">{formatNumber(data.total_companies)}</div>
          <div className="metric-unit">社</div>
        </div>
        <div className="metric-card">
          <div className="metric-label">補助金総額</div>
          <div className="metric-value">{formatNumber(data.total_subsidies / 100_000_000)}</div>
          <div className="metric-unit">億円</div>
        </div>
        <div className="metric-card">
          <div className="metric-label">1社あたり平均補助金</div>
          <div className="metric-value">{formatNumber(data.avg_subsidy_per_company / 1_000_000)}</div>
          <div className="metric-unit">百万円</div>
        </div>
        <div className="metric-card">
          <div className="metric-label">平均成功確度</div>
          <div className="metric-value">{Math.round(data.avg_success_probability)}</div>
          <div className="metric-unit">%</div>
        </div>
      </div>

      <div className="challenges-summary">
        <h3>2026年・2027年問題の概況</h3>
        <div className="challenge-metrics">
          <div className="challenge-metric">
            <span className="label">対象課題数</span>
            <span className="value">{data.total_challenges}</span>
          </div>
          <div className="challenge-metric">
            <span className="label">AI解決可能な課題</span>
            <span className="value">{data.ai_solvable_challenges}</span>
          </div>
          <div className="challenge-metric">
            <span className="label">AI解決率</span>
            <span className="value">
              {Math.round((data.ai_solvable_challenges / data.total_challenges) * 100)}%
            </span>
          </div>
        </div>
      </div>
    </div>
  );
};

const ClassificationSection: React.FC<{ data: DashboardData }> = ({ data }) => {
  const classifications = [
    { key: 'プラットフォーム型', color: '#FF6B6B' },
    { key: 'リユース・循環型', color: '#4ECDC4' },
    { key: '自動化・省人化', color: '#45B7D1' },
    { key: 'DX・デジタル化', color: '#FFA07A' },
    { key: '多角化・事業拡大', color: '#98D8C8' },
    { key: 'ニッチ化・高付加価値化', color: '#F7DC6F' }
  ];

  return (
    <div className="section classification-section">
      <h2>6分類別の分析</h2>
      <div className="classification-grid">
        {classifications.map(({ key, color }) => {
          const count = data.classification_distribution[key] || 0;
          const percentage = data.total_companies > 0 
            ? ((count / data.total_companies) * 100).toFixed(1)
            : '0';
          
          return (
            <div key={key} className="classification-card">
              <div className="classification-name">{key}</div>
              <div className="classification-bar">
                <div
                  className="bar-fill"
                  style={{
                    width: `${percentage}%`,
                    backgroundColor: color
                  }}
                />
              </div>
              <div className="classification-stats">
                <span className="count">{count}社</span>
                <span className="percentage">{percentage}%</span>
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
};

const RegionalSection: React.FC = () => {
  const [data, setData] = useState<any>(null);

  useEffect(() => {
    axios.get(`${process.env.REACT_APP_API_URL}/analysis/regional`)
      .then(response => setData(response.data))
      .catch(error => console.error('地域別分析の取得に失敗:', error));
  }, []);

  return (
    <div className="section regional-section">
      <h2>地域別分析</h2>
      {data ? (
        <div className="regional-grid">
          {data.map((region: any) => (
            <div key={region.region} className="regional-card">
              <h3>{region.region}</h3>
              <div className="region-stats">
                <p>企業数: <strong>{region.total_companies}社</strong></p>
                <p>補助金総額: <strong>{(region.total_subsidy / 100_000_000).toFixed(1)}億円</strong></p>
                <p>成功率: <strong>{Math.round(region.success_rate)}%</strong></p>
              </div>
            </div>
          ))}
        </div>
      ) : (
        <div>読み込み中...</div>
      )}
    </div>
  );
};

const IndustrySection: React.FC = () => {
  const [data, setData] = useState<any>(null);

  useEffect(() => {
    axios.get(`${process.env.REACT_APP_API_URL}/analysis/industry`)
      .then(response => setData(response.data.slice(0, 10))) // TOP 10
      .catch(error => console.error('産業別分析の取得に失敗:', error));
  }, []);

  return (
    <div className="section industry-section">
      <h2>産業別分析（TOP 10）</h2>
      {data ? (
        <table className="industry-table">
          <thead>
            <tr>
              <th>産業分類</th>
              <th>企業数</th>
              <th>補助金総額</th>
              <th>1社平均</th>
              <th>成功確度</th>
            </tr>
          </thead>
          <tbody>
            {data.map((industry: any) => (
              <tr key={industry.industry_major}>
                <td>{industry.industry_major}</td>
                <td>{industry.total_companies}社</td>
                <td>{(industry.total_subsidy / 100_000_000).toFixed(1)}億円</td>
                <td>{(industry.avg_subsidy_per_company / 1_000_000).toFixed(1)}百万円</td>
                <td>{Math.round(industry.avg_success_probability)}%</td>
              </tr>
            ))}
          </tbody>
        </table>
      ) : (
        <div>読み込み中...</div>
      )}
    </div>
  );
};

const ChallengesSection: React.FC<{ data: DashboardData }> = ({ data }) => {
  const [rankings, setRankings] = useState<any[]>([]);

  useEffect(() => {
    axios.get(`${process.env.REACT_APP_API_URL}/challenges/ranking`)
      .then(response => setRankings(response.data.slice(0, 15))) // TOP 15
      .catch(error => console.error('課題ランキングの取得に失敗:', error));
  }, []);

  return (
    <div className="section challenges-section">
      <h2>2026年・2027年問題ランキング</h2>
      {rankings.length > 0 ? (
        <table className="challenges-table">
          <thead>
            <tr>
              <th>順位</th>
              <th>課題名</th>
              <th>視点</th>
              <th>影響企業数</th>
              <th>インパクト度</th>
              <th>AI解決</th>
              <th>優先度</th>
            </tr>
          </thead>
          <tbody>
            {rankings.map((challenge) => (
              <tr key={challenge.rank}>
                <td className="rank">{challenge.rank}</td>
                <td>{challenge.challenge_name}</td>
                <td className={`perspective perspective-${challenge.perspective}`}>
                  {challenge.perspective}
                </td>
                <td>{challenge.affected_companies}社</td>
                <td>{Math.round(challenge.overall_impact_score)}</td>
                <td>{challenge.ai_solvable ? '○' : '×'}</td>
                <td className={`priority priority-${challenge.priority_level}`}>
                  {challenge.priority_level}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      ) : (
        <div>読み込み中...</div>
      )}
    </div>
  );
};

export default Dashboard;
