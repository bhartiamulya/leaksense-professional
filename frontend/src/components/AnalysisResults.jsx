import React, { useState } from 'react'
import { useMutation } from 'react-query'
import toast from 'react-hot-toast'
import { 
  ArrowLeft, 
  Download, 
  Eye, 
  EyeOff,
  AlertTriangle,
  CheckCircle,
  Clock,
  MapPin,
  FileText,
  Loader2,
  TrendingUp,
  Activity
} from 'lucide-react'
import { api } from '../api/client'
import ConfidenceCard from './ConfidenceCard'
import CauseCard from './CauseCard'

const AnalysisResults = ({ data, onNewAnalysis, originalImage }) => {
  const [activeTab, setActiveTab] = useState('overview')
  const [showBlueprint, setShowBlueprint] = useState(true)

  const reportMutation = useMutation(api.generateReport, {
    onSuccess: (response) => {
      const reportName = response.data.report_path
      downloadReport(reportName)
    },
    onError: (error) => {
      toast.error('Failed to generate report')
    },
  })

  const downloadReport = async (reportName) => {
    try {
      const response = await api.downloadReport(reportName)
      const url = window.URL.createObjectURL(new Blob([response.data]))
      const link = document.createElement('a')
      link.href = url
      link.setAttribute('download', reportName)
      document.body.appendChild(link)
      link.click()
      link.remove()
      window.URL.revokeObjectURL(url)
      toast.success('Report downloaded successfully!')
    } catch (error) {
      toast.error('Failed to download report')
    }
  }

  const handleGenerateReport = () => {
    reportMutation.mutate(data)
  }

  const { detection, diagnosis, blueprint } = data
  const defects = detection?.defects || []
  const totalDefects = detection?.total_defects || 0

  const getSeverityColor = (severity) => {
    switch (severity?.toLowerCase()) {
      case 'severe': return 'text-danger-600 bg-danger-100'
      case 'moderate': return 'text-warning-600 bg-warning-100'
      case 'minor': return 'text-success-600 bg-success-100'
      default: return 'text-gray-600 bg-gray-100'
    }
  }

  const getPriorityColor = (priority) => {
    switch (priority?.toLowerCase()) {
      case 'high': return 'text-danger-600 bg-danger-100'
      case 'medium': return 'text-warning-600 bg-warning-100'
      case 'low': return 'text-success-600 bg-success-100'
      default: return 'text-gray-600 bg-gray-100'
    }
  }

  const tabs = [
    { id: 'overview', name: 'Overview', icon: Activity },
    { id: 'defects', name: 'Defects', icon: AlertTriangle },
    { id: 'blueprint', name: 'Blueprint', icon: MapPin },
    { id: 'diagnosis', name: 'Diagnosis', icon: FileText },
    { id: 'estimate', name: 'Cost Estimate', icon: Clock },
  ]

  return (
    <div className="max-w-7xl mx-auto space-y-6">
      {/* Header */}
      <div className="flex items-center justify-between">
        <div className="flex items-center space-x-4">
          <button
            onClick={onNewAnalysis}
            className="btn-secondary"
          >
            <ArrowLeft className="h-4 w-4 mr-2" />
            New Analysis
          </button>
          <div>
            <h1 className="text-2xl font-bold text-gray-900">
              Analysis Results
            </h1>
            <p className="text-sm text-gray-500">
              {new Date(data.timestamp).toLocaleString()}
            </p>
          </div>
        </div>
        <button
          onClick={handleGenerateReport}
          disabled={reportMutation.isLoading}
          className="btn-primary"
        >
          {reportMutation.isLoading ? (
            <>
              <Loader2 className="h-4 w-4 mr-2 animate-spin" />
              Generating...
            </>
          ) : (
            <>
              <Download className="h-4 w-4 mr-2" />
              Download Report
            </>
          )}
        </button>
      </div>

      {/* Summary Cards */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-8">
        <div className="card">
          <div>
            <p className="text-sm font-medium text-gray-500">Total Defects</p>
            <p className="text-2xl font-bold text-gray-900">{data.detection?.total_defects || 0}</p>
          </div>
        </div>

        <div className="card">
          <div>
            <p className="text-sm font-medium text-gray-500">Severity</p>
            <p className="text-2xl font-bold text-gray-900 capitalize">
              {data.diagnosis?.overall_severity || 'Unknown'}
            </p>
          </div>
        </div>

        <div className="card">
          <div>
            <p className="text-sm font-medium text-gray-500">Confidence</p>
            <p className="text-2xl font-bold text-gray-900">
              {Math.round((data.diagnosis?.confidence || 0) * 100)}%
            </p>
          </div>
        </div>

        <div className="card">
          <div>
            <p className="text-sm font-medium text-gray-500">Priority</p>
            <p className="text-2xl font-bold text-gray-900 capitalize">
              {data.diagnosis?.priority || 'Medium'}
            </p>
          </div>
        </div>
      </div>

      {/* Tabs */}
      <div className="border-b border-gray-200">
        <nav className="-mb-px flex space-x-8">
          {tabs.map((tab) => {
            const Icon = tab.icon
            return (
              <button
                key={tab.id}
                onClick={() => setActiveTab(tab.id)}
                className={`py-2 px-1 border-b-2 font-medium text-sm flex items-center ${
                  activeTab === tab.id
                    ? 'border-primary-500 text-primary-600'
                    : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
                }`}
              >
                <Icon className="h-4 w-4 mr-2" />
                {tab.name}
              </button>
            )
          })}
        </nav>
      </div>

      {/* Tab Content */}
      <div className="space-y-6">
        {activeTab === 'overview' && (
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
            {/* Original Image */}
            {originalImage && (
              <div className="card">
                <h3 className="text-lg font-semibold text-gray-900 mb-4">
                  Original Image
                </h3>
                <img
                  src={originalImage}
                  alt="Original"
                  className="w-full rounded-lg border border-gray-200"
                />
              </div>
            )}

            {/* Overall Assessment */}
            <div className="card">
              <h3 className="text-lg font-semibold text-gray-900 mb-4">
                Overall Assessment
              </h3>
              <p className="text-gray-700 mb-4">
                {diagnosis?.overall_assessment || 'No assessment available.'}
              </p>
              
              {diagnosis?.probable_causes && diagnosis.probable_causes.length > 0 && (
                <div>
                  <h4 className="font-medium text-gray-900 mb-2">Key Findings:</h4>
                  <ul className="space-y-1">
                    {diagnosis.probable_causes.slice(0, 3).map((cause, index) => (
                      <li key={index} className="text-sm text-gray-600 flex items-start">
                        <span className="text-primary-600 mr-2">•</span>
                        {cause}
                      </li>
                    ))}
                  </ul>
                </div>
              )}
            </div>
          </div>
        )}

        {activeTab === 'defects' && (
          <div className="space-y-4">
            {defects.length > 0 ? (
              defects.map((defect, index) => (
                <div key={index} className="card">
                  <div className="flex items-start justify-between">
                    <div className="flex-1">
                      <div className="flex items-center space-x-3 mb-2">
                        <h3 className="text-lg font-semibold text-gray-900">
                          {defect.type.replace('_', ' ').replace(/\b\w/g, l => l.toUpperCase())}
                        </h3>
                        <span className={`inline-flex px-2 py-1 text-xs font-medium rounded-full ${getSeverityColor(defect.severity)}`}>
                          {defect.severity?.toUpperCase()}
                        </span>
                      </div>
                      <div className="grid grid-cols-2 md:grid-cols-4 gap-4 text-sm">
                        <div>
                          <span className="text-gray-500">Confidence:</span>
                          <span className="ml-1 font-medium">{Math.round(defect.confidence * 100)}%</span>
                        </div>
                        <div>
                          <span className="text-gray-500">Location:</span>
                          <span className="ml-1 font-medium">({defect.center[0]}, {defect.center[1]})</span>
                        </div>
                        <div>
                          <span className="text-gray-500">Area:</span>
                          <span className="ml-1 font-medium">{Math.round(defect.area || 0)} px²</span>
                        </div>
                        <div>
                          <span className="text-gray-500">Severity:</span>
                          <span className="ml-1 font-medium">{defect.severity}</span>
                        </div>
                      </div>
                    </div>
                  </div>
                </div>
              ))
            ) : (
              <div className="card text-center py-8">
                <CheckCircle className="h-12 w-12 text-success-500 mx-auto mb-4" />
                <h3 className="text-lg font-medium text-gray-900 mb-2">
                  No Defects Detected
                </h3>
                <p className="text-gray-600">
                  The analysis did not identify any structural defects in the uploaded image.
                </p>
              </div>
            )}
          </div>
        )}

        {activeTab === 'blueprint' && (
          <div className="space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-lg font-semibold text-gray-900">
                Blueprint Visualization
              </h3>
              <button
                onClick={() => setShowBlueprint(!showBlueprint)}
                className="btn-secondary"
              >
                {showBlueprint ? (
                  <>
                    <EyeOff className="h-4 w-4 mr-2" />
                    Hide Blueprint
                  </>
                ) : (
                  <>
                    <Eye className="h-4 w-4 mr-2" />
                    Show Blueprint
                  </>
                )}
              </button>
            </div>

            {showBlueprint && blueprint && (
              <div className="card">
                <h4 className="text-lg font-semibold text-gray-900 mb-4">
                  Technical Blueprint Analysis
                </h4>
                {blueprint.blueprint_image ? (
                  <div className="bg-white p-4 rounded-lg border">
                    <img 
                      src={`data:image/png;base64,${blueprint.blueprint_image}`}
                      alt="Technical Blueprint"
                      className="w-full h-auto max-w-4xl mx-auto"
                      style={{ maxHeight: '600px', objectFit: 'contain' }}
                    />
                    <div className="mt-4 text-sm text-gray-600">
                      <p><strong>Legend:</strong></p>
                      <div className="grid grid-cols-2 md:grid-cols-4 gap-2 mt-2">
                        <div className="flex items-center">
                          <div className="w-4 h-4 bg-red-500 border border-black mr-2 flex items-center justify-center text-white text-xs font-bold">C</div>
                          <span>Crack</span>
                        </div>
                        <div className="flex items-center">
                          <div className="w-4 h-4 bg-orange-500 border border-black mr-2 flex items-center justify-center text-white text-xs font-bold">W</div>
                          <span>Water Stain</span>
                        </div>
                        <div className="flex items-center">
                          <div className="w-4 h-4 bg-blue-500 border border-black mr-2 flex items-center justify-center text-white text-xs font-bold">D</div>
                          <span>Damp Patch</span>
                        </div>
                        <div className="flex items-center">
                          <div className="w-4 h-4 bg-green-500 border border-black mr-2 flex items-center justify-center text-white text-xs font-bold">P</div>
                          <span>Paint Bubble</span>
                        </div>
                      </div>
                    </div>
                  </div>
                ) : (
                  <div className="text-center py-8 text-gray-500">
                    <p>Technical blueprint not available</p>
                  </div>
                )}
              </div>
            )}

            {blueprint?.defect_zones && blueprint.defect_zones.length > 0 && (
              <div className="card">
                <h4 className="text-lg font-semibold text-gray-900 mb-4">
                  High-Risk Zones
                </h4>
                <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                  {blueprint.defect_zones.map((zone, index) => (
                    <div key={zone.id} className="border border-gray-200 rounded-lg p-4">
                      <div className="flex items-center justify-between mb-2">
                        <h5 className="font-medium text-gray-900">
                          Zone {index + 1}
                        </h5>
                        <span className={`inline-flex px-2 py-1 text-xs font-medium rounded-full ${
                          zone.risk_level === 'high_risk' ? 'text-danger-600 bg-danger-100' :
                          zone.risk_level === 'medium_risk' ? 'text-warning-600 bg-warning-100' :
                          'text-success-600 bg-success-100'
                        }`}>
                          {zone.risk_level.replace('_', ' ').toUpperCase()}
                        </span>
                      </div>
                      <p className="text-sm text-gray-600">
                        {zone.defect_count} defect{zone.defect_count !== 1 ? 's' : ''} detected
                      </p>
                      <p className="text-sm text-gray-600">
                        Types: {zone.defect_types.join(', ')}
                      </p>
                    </div>
                  ))}
                </div>
              </div>
            )}
          </div>
        )}

        {activeTab === 'diagnosis' && (
          <div className="space-y-6">
            <CauseCard 
              causes={data.diagnosis?.probable_causes || []}
              confidence={data.diagnosis?.confidence || 0}
            />
            
            <ConfidenceCard 
              suggestions={data.diagnosis?.repair_suggestions || []}
              priority={data.diagnosis?.priority || 'medium'}
            />

          </div>
        )}

        {activeTab === 'estimate' && (
          <div className="space-y-6">
            <div className="card">
              <h3 className="text-lg font-semibold text-gray-900 mb-4">
                Professional Cost Estimate
              </h3>
              
              {data.cost_estimate ? (
                <div className="space-y-6">
                  <div className="bg-gray-50 p-4 rounded-lg">
                    <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                      <div className="text-center">
                        <p className="text-sm text-gray-500">Minimum</p>
                        <p className="text-2xl font-bold text-gray-900">
                          ₹{data.cost_estimate.total_estimate?.min?.toLocaleString('en-IN') || '0'}
                        </p>
                      </div>
                      <div className="text-center">
                        <p className="text-sm text-gray-500">Average</p>
                        <p className="text-3xl font-bold text-primary-600">
                          ₹{data.cost_estimate.total_estimate?.average?.toLocaleString('en-IN') || '0'}
                        </p>
                      </div>
                      <div className="text-center">
                        <p className="text-sm text-gray-500">Maximum</p>
                        <p className="text-2xl font-bold text-gray-900">
                          ₹{data.cost_estimate.total_estimate?.max?.toLocaleString('en-IN') || '0'}
                        </p>
                      </div>
                    </div>
                  </div>

                  {data.cost_estimate.repair_breakdown && data.cost_estimate.repair_breakdown.length > 0 && (
                    <div>
                      <h4 className="font-semibold text-gray-900 mb-3">Repair Breakdown</h4>
                      <div className="space-y-3">
                        {data.cost_estimate.repair_breakdown.map((repair, index) => (
                          <div key={index} className="border border-gray-200 rounded-lg p-4">
                            <div className="flex justify-between items-start mb-2">
                              <div>
                                <h5 className="font-medium text-gray-900">
                                  {repair.defect_type} - {repair.severity}
                                </h5>
                                <p className="text-sm text-gray-600">Location: {repair.location}</p>
                              </div>
                              <div className="text-right">
                                <p className="font-semibold text-gray-900">₹{repair.estimated_cost?.toLocaleString('en-IN')}</p>
                                <p className="text-xs text-gray-500">{repair.cost_range}</p>
                              </div>
                            </div>
                          </div>
                        ))}
                      </div>
                    </div>
                  )}
                </div>
              ) : (
                <div className="text-center py-8 text-gray-500">
                  <p>Cost estimate not available</p>
                </div>
              )}
            </div>
          </div>
        )}
      </div>
    </div>
  )
}

export default AnalysisResults
