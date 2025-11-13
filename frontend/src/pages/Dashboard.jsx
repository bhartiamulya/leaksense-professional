import React from 'react'
import { Link } from 'react-router-dom'
import { useQuery } from 'react-query'
import { 
  Upload, 
  FileText, 
  Activity,
  AlertTriangle,
  CheckCircle,
  Clock,
  TrendingUp
} from 'lucide-react'
import { api } from '../api/client'

const Dashboard = () => {
  const { data: healthData, isLoading: healthLoading } = useQuery(
    'health',
    api.healthCheck,
    {
      refetchInterval: 30000, 
    }
  )

  const quickActions = [
    {
      title: 'Upload Image',
      description: 'Analyze ceiling or wall images for structural defects',
      icon: Upload,
      href: '/upload',
      color: 'bg-primary-500 hover:bg-primary-600',
    },
    {
      title: 'View Reports',
      description: 'Access previous analysis reports and documentation',
      icon: FileText,
      href: '/reports',
      color: 'bg-success-500 hover:bg-success-600',
    },
  ]

  const features = [
    {
      title: 'Computer Vision Analysis',
      description: 'Professional-grade defect detection using advanced image analysis. Identifies cracks, water damage, and structural issues.',
      icon: Activity,
    },
    {
      title: 'Cost Estimation',
      description: 'Accurate repair cost estimates with material lists, labor hours, and timeline projections for professional quotes.',
      icon: TrendingUp,
    },
    {
      title: 'Technical Documentation',
      description: 'Generate professional work orders, technical blueprints, and detailed reports for client documentation.',
      icon: CheckCircle,
    },
    {
      title: 'Plumber Tools',
      description: 'Professional toolkit with material costs, labor rates, and industry-standard repair procedures.',
      icon: FileText,
    },
  ]

  return (
    <div className="space-y-8">

      {/* System Status */}
      <div className="card">
        <div className="flex items-center justify-between">
          <div className="flex items-center">
            <div className={`w-3 h-3 rounded-full mr-3 ${
              healthLoading ? 'bg-yellow-400 animate-pulse' : 
              healthData ? 'bg-green-400' : 'bg-red-400'
            }`} />
            <span className="text-sm font-medium text-gray-900">
              System Status: {healthLoading ? 'Checking...' : healthData ? 'Online' : 'Offline'}
            </span>
          </div>
          <div className="text-sm text-gray-500">
            {healthData?.data?.timestamp && new Date(healthData.data.timestamp).toLocaleString()}
          </div>
        </div>
      </div>

      {/* Quick Actions */}
      <div>
        <h2 className="text-2xl font-bold text-gray-900 mb-6">Quick Actions</h2>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          {quickActions.map((action) => {
            const Icon = action.icon
            return (
              <Link
                key={action.title}
                to={action.href}
                className="group block"
              >
                <div className="card hover:shadow-lg transition-shadow duration-200">
                  <div>
                    <h3 className="text-lg font-semibold text-gray-900 group-hover:text-primary-600 transition-colors mb-2">
                      {action.title}
                    </h3>
                    <p className="text-sm text-gray-600">
                      {action.description}
                    </p>
                  </div>
                </div>
              </Link>
            )
          })}
        </div>
      </div>


      {/* Call to Action */}
      <div className="text-center">
        <div className="card bg-white text-gray-900 border border-gray-200">
          <h2 className="text-2xl font-bold mb-4">Ready to Get Started?</h2>
          <p className="text-gray-600 mb-6">
            Upload your structural images to begin professional defect analysis.
          </p>
          <div className="flex justify-center">
            <Link
              to="/upload"
              className="btn-primary"
            >
              Start Analysis
            </Link>
          </div>
        </div>
      </div>
    </div>
  )
}

export default Dashboard
