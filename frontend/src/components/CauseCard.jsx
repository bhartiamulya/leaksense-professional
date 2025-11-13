import React from 'react'
import { Search, TrendingUp, AlertCircle } from 'lucide-react'

const CauseCard = ({ causes, confidence }) => {
  const getConfidenceLevel = (confidence) => {
    if (confidence >= 0.8) return { level: 'High', color: 'text-success-600', bgColor: 'bg-success-100' }
    if (confidence >= 0.6) return { level: 'Medium', color: 'text-warning-600', bgColor: 'bg-warning-100' }
    if (confidence >= 0.4) return { level: 'Low', color: 'text-danger-600', bgColor: 'bg-danger-100' }
    return { level: 'Very Low', color: 'text-gray-600', bgColor: 'bg-gray-100' }
  }

  const confidenceInfo = getConfidenceLevel(confidence)
  const confidencePercentage = Math.round(confidence * 100)

  const getCauseIcon = (cause) => {
    const lowerCause = cause.toLowerCase()
    if (lowerCause.includes('water') || lowerCause.includes('leak') || lowerCause.includes('moisture')) {
      return 'W'
    }
    if (lowerCause.includes('structural') || lowerCause.includes('settlement') || lowerCause.includes('foundation')) {
      return 'S'
    }
    if (lowerCause.includes('thermal') || lowerCause.includes('temperature') || lowerCause.includes('expansion')) {
      return 'T'
    }
    if (lowerCause.includes('paint') || lowerCause.includes('surface') || lowerCause.includes('coating')) {
      return 'P'
    }
    if (lowerCause.includes('ventilation') || lowerCause.includes('humidity') || lowerCause.includes('condensation')) {
      return 'V'
    }
    return 'D'
  }

  const getCausePriority = (cause) => {
    const lowerCause = cause.toLowerCase()
    if (lowerCause.includes('significant') || lowerCause.includes('major') || lowerCause.includes('severe')) {
      return 'high'
    }
    if (lowerCause.includes('progressive') || lowerCause.includes('moderate') || lowerCause.includes('developing')) {
      return 'medium'
    }
    return 'low'
  }

  const getPriorityStyle = (priority) => {
    switch (priority) {
      case 'high':
        return 'border-l-4 border-danger-500 bg-danger-50'
      case 'medium':
        return 'border-l-4 border-warning-500 bg-warning-50'
      default:
        return 'border-l-4 border-success-500 bg-success-50'
    }
  }

  return (
    <div className="card">
      <div className="flex items-start space-x-4">
        <div className="p-3 bg-primary-100 rounded-lg">
          <Search className="h-6 w-6 text-primary-600" />
        </div>
        
        <div className="flex-1">
          <div className="flex items-center justify-between mb-4">
            <h3 className="text-lg font-semibold text-gray-900">
              Probable Causes Analysis
            </h3>
            <div className="flex items-center space-x-2">
              <TrendingUp className={`h-4 w-4 ${confidenceInfo.color}`} />
              <span className={`inline-flex px-3 py-1 text-sm font-medium rounded-full ${confidenceInfo.color} ${confidenceInfo.bgColor}`}>
                {confidenceInfo.level} Confidence ({confidencePercentage}%)
              </span>
            </div>
          </div>

          {/* Confidence Bar */}
          <div className="mb-6">
            <div className="flex items-center justify-between text-sm text-gray-600 mb-2">
              <span>Analysis Confidence</span>
              <span>{confidencePercentage}%</span>
            </div>
            <div className="w-full bg-gray-200 rounded-full h-2">
              <div 
                className={`h-2 rounded-full transition-all duration-500 ${
                  confidence >= 0.8 ? 'bg-success-500' :
                  confidence >= 0.6 ? 'bg-warning-500' :
                  confidence >= 0.4 ? 'bg-danger-500' : 'bg-gray-500'
                }`}
                style={{ width: `${confidencePercentage}%` }}
              />
            </div>
          </div>

          {causes && causes.length > 0 ? (
            <div className="space-y-3">
              <h4 className="font-medium text-gray-900 mb-3">
                Identified Probable Causes:
              </h4>
              {causes.map((cause, index) => {
                const priority = getCausePriority(cause)
                const icon = getCauseIcon(cause)
                const priorityStyle = getPriorityStyle(priority)
                
                return (
                  <div key={index} className={`p-4 rounded-lg ${priorityStyle}`}>
                    <div className="flex items-start space-x-3">
                      <div className="flex-1">
                        <p className="text-gray-800 font-medium leading-relaxed">
                          {cause}
                        </p>
                        {priority === 'high' && (
                          <div className="flex items-center mt-2 text-xs text-danger-700">
                            <AlertCircle className="h-3 w-3 mr-1" />
                            High priority - requires immediate attention
                          </div>
                        )}
                      </div>
                      <div className="flex-shrink-0">
                        <span className={`inline-flex px-2 py-1 text-xs font-medium rounded-full ${
                          priority === 'high' ? 'text-danger-700 bg-danger-100' :
                          priority === 'medium' ? 'text-warning-700 bg-warning-100' :
                          'text-success-700 bg-success-100'
                        }`}>
                          {priority.toUpperCase()}
                        </span>
                      </div>
                    </div>
                  </div>
                )
              })}
            </div>
          ) : (
            <div className="text-center py-6">
              <Search className="h-8 w-8 text-gray-400 mx-auto mb-2" />
              <p className="text-gray-500 text-sm">
                No specific causes identified in the analysis
              </p>
            </div>
          )}

          {/* Analysis Notes */}
          <div className="mt-6 p-4 bg-blue-50 rounded-lg border border-blue-200">
            <h4 className="font-medium text-blue-900 mb-2">Analysis Notes</h4>
            <div className="text-sm text-blue-800 space-y-1">
              <p>• This analysis is based on visual inspection and pattern recognition</p>
              <p>• Multiple factors may contribute to the observed defects</p>
              <p>• Professional inspection is recommended for definitive diagnosis</p>
              {confidence < 0.6 && (
                <p className="font-medium text-blue-900">
                  • Low confidence suggests additional investigation may be needed
                </p>
              )}
            </div>
          </div>

          {/* Next Steps */}
          <div className="mt-4 text-xs text-gray-600 border-t border-gray-200 pt-3">
            <p>
              <strong>Next Steps:</strong> Consider consulting with a qualified professional 
              to confirm the diagnosis and develop a comprehensive repair plan.
            </p>
          </div>
        </div>
      </div>
    </div>
  )
}

export default CauseCard
